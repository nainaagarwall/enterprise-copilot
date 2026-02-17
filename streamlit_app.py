import streamlit as st
import requests

# Page config
st.set_page_config(page_title="Enterprise AI Copilot", layout="wide")

st.title("🤖 Enterprise AI Copilot")
st.write("Ask questions about your internal documents")

# Input box
question = st.text_input("Enter your question")

# Ask button
if st.button("Ask"):

    if question.strip() == "":
        st.warning("Please enter a question")
    else:
        with st.spinner("Thinking..."):

            try:
                response = requests.post(
                    "http://localhost:8000/ask",
                    json={"question": question}
                )

                if response.status_code == 200:
                    answer = response.json()["answer"]

                    st.success("Answer:")
                    st.write(answer)

                else:
                    st.error("API Error")

            except Exception as e:
                st.error(f"Connection failed: {e}")
