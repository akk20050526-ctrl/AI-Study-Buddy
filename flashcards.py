import streamlit as st
import ollama
import json


def show_flashcards(model):

    st.header("🧠 AI Flashcard Generator")
    st.caption("Practise active recall and revise important concepts.")

    if "flashcards" not in st.session_state:
        st.session_state.flashcards = []

    if "card_index" not in st.session_state:
        st.session_state.card_index = 0

    if "show_answer" not in st.session_state:
        st.session_state.show_answer = False

    topic = st.text_input("Enter a study topic")

    count = st.selectbox(
        "Number of flashcards",
        [3, 5, 8]
    )

    if st.button("Generate Flashcards"):

        if not topic.strip():
            st.warning("Please enter a topic.")

        else:
            with st.spinner("Generating flashcards..."):

                prompt = f"""
Generate exactly {count} educational flashcards.

Topic: {topic}

Keep questions and answers short and accurate.

Return only JSON in this format:

{{
    "flashcards": [
        {{
            "question": "Question here",
            "answer": "Answer here"
        }}
    ]
}}
"""

                try:
                    response = ollama.chat(
                        model=model,
                        messages=[
                            {
                                "role": "user",
                                "content": prompt
                            }
                        ],
                        format="json",
                        options={
                            "temperature": 0.2,
                            "num_ctx": 2048,
                            "num_predict": 1200
                        }
                    )

                    data = json.loads(
                        response["message"]["content"]
                    )

                    cards = data["flashcards"]

                    if not isinstance(cards, list) or len(cards) != count:
                        raise ValueError("Unexpected number of flashcards.")

                    for card in cards:

                        if (
                            not isinstance(card, dict)
                            or not isinstance(card.get("question"), str)
                            or not isinstance(card.get("answer"), str)
                            or not card["question"].strip()
                            or not card["answer"].strip()
                        ):
                            raise ValueError("Invalid flashcard format.")

                    st.session_state.flashcards = cards
                    st.session_state.card_index = 0
                    st.session_state.show_answer = False

                    st.success("Flashcards generated!")

                except Exception as e:
                    st.error(f"Flashcard Error: {e}")

    cards = st.session_state.flashcards

    if cards:

        col1, col2, col3 = st.columns(3)

        with col1:
            if st.button("⬅ Previous"):
                st.session_state.card_index = max(
                    0,
                    st.session_state.card_index - 1
                )
                st.session_state.show_answer = False

        with col2:
            if st.button("🔄 Flip Card"):
                st.session_state.show_answer = (
                    not st.session_state.show_answer
                )

        with col3:
            if st.button("Next ➡"):
                st.session_state.card_index = min(
                    len(cards) - 1,
                    st.session_state.card_index + 1
                )
                st.session_state.show_answer = False

        index = st.session_state.card_index
        card = cards[index]

        st.progress((index + 1) / len(cards))

        st.caption(
            f"Flashcard {index + 1} of {len(cards)}"
        )

        with st.container(border=True):

            if st.session_state.show_answer:
                st.subheader("Answer")
                st.write(card["answer"])

            else:
                st.subheader("Question")
                st.write(card["question"])