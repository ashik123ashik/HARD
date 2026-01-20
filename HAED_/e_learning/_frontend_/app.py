# import streamlit as st
# import requests

# st.title("E-Learning Platform 📖")

# st.session_state.setdefault("material", "")
# st.session_state.setdefault("practice", "")
# st.session_state.setdefault("quiz", [])
# st.session_state.setdefault("answers", {})
# st.session_state.setdefault("submitted", False)
# st.session_state.setdefault("language", "English")

# st.sidebar.header("Learning 📖")
# topic = st.sidebar.text_input(" YourTopic")

# if st.sidebar.button(" Learn"):
#     res = requests.post( f"{"backend:8000"}/learning/generate",
#         json={"topic": topic, "language": st.session_state.language}
#     )
#     data = res.json()
#     st.session_state.material = data["material"]
#     st.session_state.practice = data["practice_questions"]

# st.sidebar.header("Quiz❔")
# quiz_topic = st.sidebar.text_input("Quiz Topic")

# if st.sidebar.button("Generate Quiz"):
#     BACKEND_URL = "https://127.0.0.1:8000"

#     res = requests.post(
#         f"{"https://127.0.0.1:8000"}/quiz/generate",
#     res = requests.post( f"{"backend:8000"}/learning/generate",

#         json={"topic": quiz_topic}
# ))
#     st.session_state.quiz = res.json()["quiz"]
#     st.session_state.answers = {}
#     st.session_state.submitted = False

# tab1, tab2, tab3 = st.tabs(["Learning📚", "Practice💪", "Quiz⁉️"])

# with tab1:
#     st.markdown(st.session_state.material or "NOT FOUND")

# with tab2:
#     st.markdown(st.session_state.practice or "No practice questions")

# with tab3:
#     for i, q in enumerate(st.session_state.quiz):
#         st.markdown(f"**Q{i+1}. {q['question']}**")
#         st.session_state.answers[i] = st.radio(
#             "Choose",
#             list(q["options"].keys()),
#             format_func=lambda x: f"{x}. {q['options'][x]}",
#             key=i
#         )

#     if st.button("Submit Answer "):
#         st.session_state.submitted = True

# if st.session_state.submitted:
#     score = sum(
#         1 for i, q in enumerate(st.session_state.quiz)
#         if st.session_state.answers.get(i) == q["answer"]
#     )
#     st.success(f"Score: {score}/{len(st.session_state.quiz)}")





import streamlit as st
import requests

BACKEND_URL = "http://127.0.0.1:8000"

st.title("E-Learning Platform 📖")


st.session_state.setdefault("material", "")
st.session_state.setdefault("practice", "")
st.session_state.setdefault("quiz", [])
st.session_state.setdefault("answers", {})
st.session_state.setdefault("submitted", False)
st.session_state.setdefault("language", "English")


st.sidebar.header("Learning 📖")
topic = st.sidebar.text_input("Your Topic")

if st.sidebar.button("Learn"):
    res = requests.post(
        f"{BACKEND_URL}/learning/generate",
        json={
            "topic": topic,
            "language": st.session_state.language
        }
    )

    if res.status_code == 200:
        data = res.json()
        st.session_state.material = data.get("material", "")
        st.session_state.practice = data.get("practice_questions", "")
    else:
        st.error("Failed to fetch learning material")


st.sidebar.header("Quiz ❔")
quiz_topic = st.sidebar.text_input("Quiz Topic")

if st.sidebar.button("Generate Quiz"):
    res = requests.post(
        f"{BACKEND_URL}/quiz/generate",
        json={"topic": quiz_topic}
    )

    if res.status_code == 200:
        st.session_state.quiz = res.json().get("quiz", [])
        st.session_state.answers = {}
        st.session_state.submitted = False
    else:
        st.error("Failed to generate quiz")

tab1, tab2, tab3 = st.tabs(["Learning 📚", "Practice 💪", "Quiz ⁉️"])

with tab1:
    st.markdown(st.session_state.material or "No learning material")

with tab2:
    st.markdown(st.session_state.practice or "No practice questions")

with tab3:
    if not st.session_state.quiz:
        st.info("Generate a quiz first")
    else:
        for i, q in enumerate(st.session_state.quiz):
            st.markdown(f"**Q{i+1}. {q['question']}**")
            st.session_state.answers[i] = st.radio(
                "Choose",
                list(q["options"].keys()),
                format_func=lambda x: f"{x}. {q['options'][x]}",
                key=f"q_{i}"
            )

        if st.button("Submit Answers"):
            st.session_state.submitted = True


if st.session_state.submitted:
    score = sum(
        1 for i, q in enumerate(st.session_state.quiz)
        if st.session_state.answers.get(i) == q["answer"]
    )
    st.success(f"Score: {score}/{len(st.session_state.quiz)}")
