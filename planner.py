import streamlit as st


def show_planner(generate_response):

    st.header("📅 AI Study Planner")
    st.caption("Create a personalized study schedule.")

    subjects = st.text_area(
        "Enter your subjects",
        placeholder="DBMS, DAA, Operating Systems"
    )

    days = st.number_input(
        "Available days",
        min_value=1,
        max_value=90,
        value=7
    )

    hours = st.slider(
        "Available study hours per day",
        1, 8, 4
    )

    goal = st.selectbox(
        "Study Goal",
        [
            "Exam Preparation",
            "Learn New Concepts",
            "Revision",
            "Interview Preparation",
            "Complete Syllabus"
        ]
    )

    if st.button("Generate Study Plan"):

        if not subjects.strip():
            st.warning("Please enter your subjects.")

        else:

            messages = [
                {
                    "role": "system",
                    "content": (
                        "You are an academic study planner. "
                        "Create a realistic study schedule "
                        "with breaks, revision and practice. "
                        "Keep the response concise."
                    )
                },
                {
                    "role": "user",
                    "content": (
                        f"Subjects: {subjects}\n"
                        f"Available days: {days}\n"
                        f"Hours per day: {hours}\n"
                        f"Goal: {goal}\n"
                        "Create a practical study timetable."
                    )
                }
            ]

            try:

                with st.spinner("Creating study plan..."):

                    st.session_state.study_plan = st.write_stream(
                        generate_response(messages)
                    )

            except Exception as e:
                st.error(f"Planner Error: {e}")

    if "study_plan" in st.session_state:

        with st.expander("View Saved Study Plan"):
            st.markdown(st.session_state.study_plan)

        st.download_button(
            "📥 Download Study Plan",
            data=st.session_state.study_plan,
            file_name="study_plan.md",
            mime="text/markdown"
        )