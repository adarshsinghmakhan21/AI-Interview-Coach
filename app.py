import streamlit as st

st.set_page_config(
    page_title="AI Interview Coach"
)

st.title("🎤 AI Interview Preparation Coach")

uploaded_file = st.file_uploader(
    "Upload Resume",
    type=["pdf"]
)

role = st.selectbox(

    "Select Job Role",

    [

    "AI Engineer",

    "GenAI Engineer",

    "Machine Learning Engineer",

    "Data Scientist"

    ]

)

if uploaded_file:

    st.success("Resume Uploaded Successfully")


if st.button("Start Interview"):

    st.write("Interview Started")

    questions=[

    "Tell me about yourself",

    "What is Transfer Learning?",

    "Difference between RAG and Fine Tuning?",

    "Why should we hire you?"

    ]

    for q in questions:

        st.write("###",q)

        answer=st.text_area(

        "Your Answer",

        key=q

        )