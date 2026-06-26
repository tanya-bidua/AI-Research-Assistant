import streamlit as st
import requests

BACKEND_URL = "http://127.0.0.1:8000"

# -------------------------------------------------
# Page Configuration
# -------------------------------------------------

st.set_page_config(
    page_title="AI Research Assistant",
    page_icon="🤖",
    layout="wide"
)

# -------------------------------------------------
# Session State
# -------------------------------------------------

if "history" not in st.session_state:
    st.session_state.history = []

if "uploaded_files" not in st.session_state:
    st.session_state.uploaded_files = []

# -------------------------------------------------
# Sidebar
# -------------------------------------------------

st.sidebar.title("📂 Uploaded PDFs")

if st.session_state.uploaded_files:

    for pdf in st.session_state.uploaded_files:
        st.sidebar.success(pdf)

else:
    st.sidebar.info("No PDF uploaded yet.")

# -------------------------------------------------
# Main Title
# -------------------------------------------------

st.title("🤖 AI Research Assistant")

st.write("Upload one or more PDFs and ask questions about them.")

st.divider()

# -------------------------------------------------
# Upload PDF
# -------------------------------------------------

uploaded_file = st.file_uploader(
    "Choose a PDF",
    type=["pdf"]
)

if uploaded_file:

    files = {
        "file": (
            uploaded_file.name,
            uploaded_file,
            "application/pdf"
        )
    }

    if st.button("📤 Upload PDF"):

        with st.spinner("Uploading and processing PDF..."):

            try:

                response = requests.post(
                    f"{BACKEND_URL}/upload",
                    files=files
                )

                response.raise_for_status()

                result = response.json()

                st.success(result["message"])

                if uploaded_file.name not in st.session_state.uploaded_files:
                    st.session_state.uploaded_files.append(uploaded_file.name)

                st.rerun()

            except Exception as e:
                st.error(f"Error: {e}")

st.divider()

# -------------------------------------------------
# Ask Question
# -------------------------------------------------

question = st.text_input(
    "💬 Ask a Question"
)

if st.button("🚀 Ask"):

    if question.strip() == "":
        st.warning("Please enter a question.")

    else:

        with st.spinner("🤖 Thinking..."):

            try:

                response = requests.post(
                    f"{BACKEND_URL}/chat",
                    json={
                        "question": question
                    }
                )

                response.raise_for_status()

                result = response.json()

                answer = result["answer"]

                st.session_state.history.append(
                    {
                        "question": question,
                        "answer": answer,
                        "sources": result["sources"]
                    }
                )

            except Exception as e:
                st.error(f"Error: {e}")

# -------------------------------------------------
# Conversation History
# -------------------------------------------------

if st.session_state.history:

    st.divider()

    st.header("💬 Conversation")

    for chat in reversed(st.session_state.history):

        st.markdown(f"### 🙋 You")
        st.write(chat["question"])

        st.markdown(f"### 🤖 Assistant")
        st.write(chat["answer"])

        st.markdown("**Sources**")

        if chat["sources"]:

            shown = set()

            for source in chat["sources"]:

                if source and source["filename"] not in shown:

                    shown.add(source["filename"])

                    st.write(
    f"📄 {source['filename']} "
    f"(Page {source['page']}, Chunk {source['chunk_number']})"
)

        else:
            st.write("No source information available.")

        st.divider()