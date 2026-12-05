import streamlit as st
from rag_pipeline import ask_bot

# Page Configuration
st.set_page_config(
    page_title="Zyro Dynamics HR Assistant",
    page_icon="🤖",
    layout="centered"
)

# Title
st.title("🤖 Zyro Dynamics HR Assistant")
st.caption("Your AI-powered HR Policy Assistant")

st.divider()

# Welcome Message
st.markdown("""
Welcome! 👋

I'm your HR assistant. I can help you with questions related to:

- Leave Policies
- Compensation and Benefits
- Employee Handbook
- Company Policies
- Travel and Expenses
""")

# Chat History
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display Previous Messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat Input
question = st.chat_input("Ask your HR-related question...")

if question:

    # Display User Question
    st.session_state.messages.append(
        {"role": "user", "content": question}
    )

    with st.chat_message("user"):
        st.markdown(question)

    # Generate RAG Answer
    with st.chat_message("assistant"):

        with st.spinner("Searching HR policies..."):
            try:
                response = ask_bot(question)

                answer = response["answer"]
                sources = response.get("sources", [])

                st.markdown(answer)

                # Display Sources
                if sources:
                    with st.expander("📚 View Sources"):
                        seen_sources = set()

                        for doc in sources:
                            source = doc.metadata.get("source", "Unknown")
                            page = doc.metadata.get("page")

                            source_key = (source, page)

                            if source_key not in seen_sources:
                                seen_sources.add(source_key)

                                if page is not None:
                                    st.write(
                                        f"**Document:** {source} | **Page:** {page + 1}"
                                    )
                                else:
                                    st.write(f"**Document:** {source}")
                

                st.session_state.messages.append(
                    {"role": "assistant", "content": answer}
                )

            except Exception as e:
                st.error(f"Something went wrong: {e}")