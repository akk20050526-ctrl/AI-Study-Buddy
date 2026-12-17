import sqlite3
import streamlit as st
import pandas as pd
from pathlib import Path
from contextlib import closing

DB_PATH = Path(__file__).with_name("study_progress.db")


# Create database
def connect_db():

    conn = sqlite3.connect(DB_PATH)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS quiz_results (
            attempt_id TEXT PRIMARY KEY,
            topic TEXT NOT NULL,
            topic_key TEXT NOT NULL,
            score INTEGER NOT NULL,
            total INTEGER NOT NULL,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    return conn


# Save quiz performance
def save_result(attempt_id, topic, score, total):

    topic = " ".join(topic.split())

    with closing(connect_db()) as conn, conn:

        conn.execute("""
            INSERT OR IGNORE INTO quiz_results
            (attempt_id, topic, topic_key, score, total)
            VALUES (?, ?, ?, ?, ?)
        """, (
            attempt_id,
            topic,
            topic.casefold(),
            score,
            total
        ))


# Student performance dashboard
def show_dashboard(generate_response):

    st.header("📊 Adaptive Learning Dashboard")

    with closing(connect_db()) as conn:

        df = pd.read_sql_query("""
            SELECT
                MIN(topic) AS Topic,
                COUNT(*) AS Quizzes,
                SUM(score) AS Correct,
                SUM(total) AS Total
            FROM quiz_results
            GROUP BY topic_key
        """, conn)

    if df.empty:
        st.info("Complete a quiz to see your progress.")
        return

    df["Accuracy (%)"] = (
        df["Correct"] / df["Total"] * 100
    ).round(1)

    average = (
        df["Correct"].sum() / df["Total"].sum()
    ) * 100

    weak_topics = df[df["Accuracy (%)"] < 70]

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Quizzes Completed",
        int(df["Quizzes"].sum())
    )

    col2.metric(
        "Average Accuracy",
        f"{average:.1f}%"
    )

    col3.metric(
        "Topics to Revise",
        len(weak_topics)
    )

    st.subheader("Topic-wise Performance")

    st.bar_chart(
        df.set_index("Topic")["Accuracy (%)"]
    )

    st.dataframe(
        df,
        hide_index=True
    )

    st.subheader("Revision Recommendations")

    if weak_topics.empty:
        st.success("No topics below 70% accuracy yet.")

    else:
        for _, row in weak_topics.iterrows():

            st.warning(
                f"Revise {row['Topic']}: "
                f"{row['Accuracy (%)']}% accuracy"
            )

        if st.button("Generate AI Revision Plan"):

            performance = weak_topics.sort_values(
                "Accuracy (%)"
            ).head(5).to_string(index=False)

            messages = [
                {
                    "role": "system",
                    "content": (
                        "You are an educational tutor. "
                        "Create a practical revision plan "
                        "based on the supplied quiz results. "
                        "Do not invent student performance data."
                    )
                },
                {
                    "role": "user",
                    "content": (
                        "My quiz performance:\n"
                        f"{performance}\n\n"
                        "Suggest concepts to revise, practice "
                        "exercises and a short study plan."
                    )
                }
            ]

            try:
                st.write_stream(
                    generate_response(messages)
                )

            except Exception as e:
                st.error(f"AI Error: {e}")
