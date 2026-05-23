import streamlit as st
import requests

st.set_page_config(
    page_title="AI Resume Extraction Engine",
    page_icon="📄",
    layout="centered"
)

st.title("📄 AI Resume Extraction Engine")

st.markdown(
    "Upload a resume PDF and extract structured information using AI."
)

uploaded_file = st.file_uploader(
    "Upload Resume PDF",
    type=["pdf"]
)

if uploaded_file is not None:

    st.success("Resume uploaded successfully")

    if st.button("Extract Resume"):

        with st.spinner("Extracting resume data using AI..."):

            try:

                response = requests.post(
                    "http://127.0.0.1:8000/extract-resume",
                    files={
                        "file": (
                            uploaded_file.name,
                            uploaded_file,
                            "application/pdf"
                        )
                    }
                )

                data = response.json()

                # HANDLE FAILED RESPONSE
                if data.get("success") == False:

                    st.error(data.get("error"))

                else:

                    result = data.get("data", {})

                    st.success("Resume Extracted Successfully")

                    st.subheader("👤 Personal Information")

                    st.write("**Name:**", result.get("name", "Not Found"))
                    st.write("**Email:**", result.get("email", "Not Found"))
                    st.write("**Phone:**", result.get("phone", "Not Found"))

                    st.subheader("🛠 Skills")

                    for skill in result.get("skills", []):
                        st.write("✅", skill)

                    st.subheader("🎓 Education")

                    st.write(result.get("education", "Not Found"))

                    st.subheader("🚀 Projects")
                    for project in result.get("projects", []):
                        st.write("📌", project)

                    st.subheader("📊 Confidence Scores")

                    confidence = result.get("confidence", {})

                    for key, value in confidence.items():
                        st.write(f"**{key.capitalize()}** : {value}")

                    

            except Exception as e:

                st.error(f"Something went wrong: {e}")