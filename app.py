
import streamlit as st
from modules.python_tutor import explain_python

st.set_page_config(
    page_title="CodeMitra AI",
    page_icon="💻",
    layout="wide"
)

# Sidebar
st.sidebar.title("💻 CodeMitra AI")
st.sidebar.write("Your Personal AI Coding Tutor")



page = st.sidebar.radio(
    "Navigation",
    ["Home", "My Learning", "AI Tutor", "Assessment", "Quiz", "Progress"]
)

# Home Page
if page == "Home":

    st.title("Welcome to CodeMitra AI 👋")
    st.subheader("Learn Smarter. Grow Faster.")

    st.write(
        "Your personal AI companion for learning programming "
        "from beginner to advanced level."
    )

    st.divider()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Learning Level", "Beginner")

    with col2:
        st.metric("Courses Available", "4")

    with col3:
        st.metric("Learning Progress", "0%")

    st.divider()

    st.header("Start Your Learning Journey 🚀")

    language = st.selectbox(
        "Choose your preferred language",
        ["English", "Hindi"]
    )

    subject = st.selectbox(
        "Choose a programming language",
        ["Python", "C++", "Java", "JavaScript"]
    )

    if st.button("Start Learning", type="primary"):
        st.success(
            f"You selected {subject} with {language} explanations!"
        )

    st.divider()

    st.header("What can you do with CodeMitra AI?")

    col1, col2 = st.columns(2)

    with col1:
        st.info("📚 Personalized Learning")
        st.write("Learn according to your knowledge level.")

        st.info("🧠 Smart Assessment")
        st.write("Understand your programming skills.")

    with col2:
        st.info("🤖 AI Tutor")
        st.write("Get simple explanations and coding guidance.")

        st.info("📊 Progress Tracking")
        st.write("Track your learning journey.")


elif page == "Assessment":

    st.title("🧠 Programming Skill Assessment")
    st.write("Test your basic Python programming knowledge.")

    with st.form("assessment_form"):

        st.subheader("Question 1")
        q1 = st.radio(
            "Which function is used to display output in Python?",
            ["input()", "print()", "display()", "show()"]
        )

        st.subheader("Question 2")
        q2 = st.radio(
            "Which data type stores multiple items in Python?",
            ["int", "float", "list", "bool"]
        )

        st.subheader("Question 3")
        q3 = st.radio(
            "Which symbol is used for comments in Python?",
            ["//", "#", "/*", "--"]
        )

        submitted = st.form_submit_button("Submit Assessment")

    if submitted:

        score = 0

        if q1 == "print()":
            score += 1

        if q2 == "list":
            score += 1

        if q3 == "#":
            score += 1

        st.divider()
        st.subheader("Your Assessment Result")

        st.metric("Your Score", f"{score}/3")

        if score == 3:
            st.success("Excellent! Suggested Level: Intermediate")
        elif score == 2:
            st.info("Good job! Suggested Level: Beginner")
        else:
            st.warning("Let's start with Python basics!")

elif page == "AI Tutor":

    st.title("🤖 CodeMitra AI - Python Tutor")

    st.write("Learn Python step by step!")

    language = st.selectbox(
        "Choose Explanation Language",
        ["English", "Hindi"]
    )

    topic = st.selectbox(
        "Choose Python Topic",
        ["Variable", "Loop", "Function", "List"]
    )

    if st.button("Explain Topic", type="primary"):

        explanation = explain_python(topic, language)

        st.subheader(f"📚 {topic}")
        st.write(explanation)



elif page == "Quiz":

    st.title("📝 Python Practice Quiz")
    st.write("Test your Python programming knowledge!")

    with st.form("python_quiz"):

        st.subheader("Question 1")
        q1 = st.radio(
            "Which keyword is used to define a function?",
            ["function", "def", "fun", "define"],
            key="quiz_q1"
        )

        st.subheader("Question 2")
        q2 = st.radio(
            "What is the output of print(2 + 3)?",
            ["23", "5", "2 + 3", "Error"],
            key="quiz_q2"
        )

        st.subheader("Question 3")
        q3 = st.radio(
            "Which symbol is used to start a comment in Python?",
            ["//", "#", "/*", "$"],
            key="quiz_q3"
        )

        submitted = st.form_submit_button("Submit Quiz")

    if submitted:

        score = 0

        if q1 == "def":
            score += 1

        if q2 == "5":
            score += 1

        if q3 == "#":
            score += 1

        st.divider()
        st.subheader("Your Quiz Result")

        st.metric("Your Score", f"{score}/3")

        if score == 3:
            st.success("Excellent! All answers are correct!")
        elif score == 2:
            st.info("Good job! Keep practising.")
        else:
            st.warning("Keep learning! Revise Python basics.")


elif page == "My Learning":
    st.title("📚 My Learning")
    st.write("Track the Python topics you have learned.")

    topics = ["Variables", "Data Types", "If-Else", "Loops", "Functions", "Lists"]

    st.subheader("Python Learning Topics")

    for topic in topics:
        st.write("📖", topic)

    st.info("Complete each topic to continue your learning journey.")


elif page == "Progress":
    st.title("📊 My Progress")
    st.write("Your learning progress overview.")

    st.metric("Available Topics", "6")
    st.metric("Completed Topics", "0")
    st.progress(0)

    st.info("Your progress will be updated as you complete lessons.")

    