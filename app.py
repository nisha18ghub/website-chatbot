import streamlit as st

from crawler import crawl_website
from text_processing import chunk_text
from vector_store import create_or_load_vectorstore
from qa_chain import get_answer


# ----------------------------
# Page Config
# ----------------------------
st.set_page_config(
    page_title="Website-Based Chatbot",
    page_icon="🌐",
    layout="centered"
)

st.title("🌐 Website-Based Chatbot")


# ----------------------------
# Session State Initialization
# ----------------------------
if "vectorstore" not in st.session_state:
    st.session_state.vectorstore = None

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []


# ----------------------------
# URL Input
# ----------------------------
url = st.text_input("Enter Website URL")


# ----------------------------
# Index Website Button
# ----------------------------
if st.button("Index Website"):
    if not url.strip():
        st.error("Please enter a valid website URL.")
    else:
        with st.spinner("Crawling and indexing website..."):
            data = crawl_website(url)

            if not data:
                st.error("Invalid or unreachable URL.")
            else:
                chunks = chunk_text(data["content"])

                if not chunks:
                    st.error("No meaningful content found on the website.")
                else:
                    metadata = [
                        {
                            "source": data["url"],
                            "title": data["title"]
                        }
                        for _ in chunks
                    ]

                    vectorstore = create_or_load_vectorstore(chunks, metadata)
                    st.session_state.vectorstore = vectorstore

                    st.success("Website indexed successfully.")


# ----------------------------
# Question Input
# ----------------------------
question = st.text_input("Ask a question")


# ----------------------------
# Handle Question (STABLE VERSION)
# ----------------------------
if question:
    if st.session_state.vectorstore is None:
        st.error("Please index a website first.")
    else:
        with st.spinner("Searching for answer..."):

            # Step 1: Retrieve top chunks
            docs = st.session_state.vectorstore.similarity_search(question, k=3)

            if not docs:
                answer = "The answer is not available on the provided website."
            else:
                # Step 2: Combine retrieved content
                combined_text = " ".join(doc.page_content.lower() for doc in docs)

                # Step 3: Extract important words from question
                question_keywords = [
                    word.lower()
                    for word in question.split()
                    if len(word) > 3
                ]

                # Step 4: Keyword overlap check
                keyword_match = any(
                    keyword in combined_text for keyword in question_keywords
                )

                if not keyword_match:
                    answer = "The answer is not available on the provided website."
                else:
                    # Step 5: Safe QA
                    answer = get_answer(question, docs)

                    if not answer or len(answer.strip()) < 5:
                        answer = "The answer is not available on the provided website."

            st.session_state.chat_history.append((question, answer))



# ----------------------------
# Display Chat History
# ----------------------------
for user_q, bot_a in st.session_state.chat_history:
    st.markdown(f"**You:** {user_q}")
    st.markdown(f"**Bot:** {bot_a}")
