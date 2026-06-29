import os
import streamlit as st

from rag_backend import (
    ask_rag,
    replace_document
)


# PAGE CONFIG

st.set_page_config(
    page_title="RAG Chatbot",
    page_icon="🤖",
    layout="wide"
)


# SESSION STATE

if "messages" not in st.session_state:
    st.session_state.messages = []

if "loaded_file_hash" not in st.session_state:
    st.session_state.loaded_file_hash = None


# SIDEBAR

with st.sidebar:

    st.title("📄 Documents")

    uploaded_file = st.file_uploader(
        "Upload PDF or DOCX",
        type=["pdf", "docx"]
    )

    if uploaded_file:

        file_bytes = uploaded_file.getvalue()

        current_file_hash = hash(
            file_bytes
        )

        # Only rebuild if a NEW file is uploaded

        if (
            st.session_state.loaded_file_hash
            != current_file_hash
        ):

            os.makedirs(
                "uploads",
                exist_ok=True
            )

            save_path = os.path.join(
                "uploads",
                uploaded_file.name
            )

            with open(
                save_path,
                "wb"
            ) as f:

                f.write(
                    file_bytes
                )

            with st.spinner(
                "Building Knowledge Base..."
            ):

                replace_document(
                    save_path
                )

            st.session_state.loaded_file_hash = (
                current_file_hash
            )

            st.success(
                f"Loaded: {uploaded_file.name}"
            )

        else:

            st.info(
                f"Current document: {uploaded_file.name}"
            )

    st.divider()

    if st.button(
        "🗑 Clear Chat"
    ):

        st.session_state.messages = []

        st.rerun()


# MAIN TITLE

st.title(
    "🤖 RAG Chatbot"
)

st.caption(
    "Ask questions about your documents"
)


# DISPLAY CHAT HISTORY

for message in st.session_state.messages:

    with st.chat_message(
        message["role"]
    ):

        st.markdown(
            message["content"]
        )


# USER INPUT

query = st.chat_input(
    "Ask a question..."
)


# PROCESS QUERY

if query:

    # Save user message

    st.session_state.messages.append(
        {
            "role": "user",
            "content": query
        }
    )

    # Show user message

    with st.chat_message(
        "user"
    ):

        st.markdown(
            query
        )

    # Generate answer

    with st.chat_message(
        "assistant"
    ):

        with st.spinner(
            "Thinking..."
        ):

            answer = ask_rag(
                query,
                st.session_state.messages
            )

            st.markdown(
                answer
            )

    # Save assistant message

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )