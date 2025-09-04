import streamlit as st
import sys, os

# Path add karo taaki rag_pipeline import ho sake
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from RAG.rag_pipeline import load_transcript, build_vector_store, build_chain, build_conversational_chain


st.set_page_config(page_title="YouTube RAG QnA", layout="wide")

st.title("🎥 YouTube Video QnA with RAG")
st.markdown("Ask questions about any YouTube video transcript!")

# Input YouTube video ID
video_id = st.text_input("Enter YouTube Video ID:", "")

if video_id:
    with st.spinner("Fetching transcript..."):
        transcript = load_transcript(video_id)

    if transcript:
        st.success("Transcript loaded successfully!")

        vector_store = build_vector_store(transcript)

        # Option: Normal Chain / Conversational Chain
        # mode = st.radio("Select Mode:", ["Normal QnA", "Conversational QnA"])
        # mode = st.radio(
        #      "Select Mode:",
        #     ["Normal QnA", "Conversational QnA"],
        #      horizontal=True
        # )

        st.markdown("""
            <style>
            .neon-button {
                display: inline-flex;
                align-items: center;
                gap: 8px;
                padding: 10px 20px;
                border: 2px solid #4A90E2;
                border-radius: 12px;
                color: #4A90E2;
                font-weight: 600;
                text-decoration: none;
                transition: all 0.3s ease;
                background: transparent;
                margin-right: 10px;
            }
            .neon-button:hover {
                background: #1a1a1a;
                color: #ffffff;
                border-color: #4A90E2;
            }
            </style>
        """, unsafe_allow_html=True)

        #2 neon buttons for mode selection
        col1, col2 = st.columns(2)

        with col1:
            if st.button("💡 Normal QnA", key="normal", use_container_width=True):
                st.session_state["mode"] = "Normal QnA"

        with col2:
            if st.button("🗨️ Conversational QnA", key="convo", use_container_width=True):
                st.session_state["mode"] = "Conversational QnA"

        # Default mode if not set
        if "mode" not in st.session_state:
            st.session_state["mode"] = "Normal QnA"

        mode = st.session_state["mode"]
        st.write(f"👉 Current Mode: **{mode}**")





        if mode == "Normal QnA":
            chain = build_chain(vector_store)
            question = st.text_input("Ask your question about the video:")

            if question:
                with st.spinner("Generating answer..."):
                    answer = chain.invoke(question)
                st.markdown("### Answer:")
                st.write(answer)

        else:  # Conversational QnA
            convo_chain = build_conversational_chain(vector_store)

            if "chat_history" not in st.session_state:
                st.session_state["chat_history"] = []

            user_input = st.text_input("Ask something (conversation mode):")

            if user_input:
                with st.spinner("Thinking..."):
                    result = convo_chain({"question": user_input})
                    st.session_state["chat_history"].append(
                        {"user": user_input, "bot": result["answer"]}
                    )

            # Show chat history
            for chat in st.session_state["chat_history"]:
                st.markdown(f"**You:** {chat['user']}")
                st.markdown(f"**Bot:** {chat['bot']}")

    else:
        st.error("Transcript not available for this video.")




