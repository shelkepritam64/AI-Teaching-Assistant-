
import streamlit as st
import requests

st.set_page_config(
    page_title="CWH AI Tutor",
    page_icon="🎓"
)

st.title("🎓 CWH AI Teaching Assistant")
st.caption("14 Lectures | 2594 Chunks | Qwen2.5 3B")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

question = st.chat_input("Ask about backend development...")

if question:

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.write(question)

    with st.chat_message("assistant"):

        try:
            with st.spinner("Searching lectures..."):

                response = requests.post(
                    "http://127.0.0.1:8000/ask",
                    json={"question": question},
                    timeout=300
                )

                response.raise_for_status()
                data = response.json()

            answer = data["answer"]

            for source in data.get("sources", []):
                answer += (
                    f"\n\n**Lecture:** {source['video_name']}"
                    f"\n\nTimestamp: {source['start']} - {source['end']}"
                )

            answer += (
                f"\n\nResponse time: {data['response_time']}s"
            )

            st.markdown(answer)

            st.session_state.messages.append({
                "role": "assistant",
                "content": answer
            })

        except Exception:
            st.error("Please check FastAPI and Ollama.")
