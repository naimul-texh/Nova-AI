import streamlit as st
from huggingface_hub import InferenceClient

st.set_page_config(page_title="NOVA AI", page_icon="✦")

st.markdown("""
<style>
.stApp {
    background: #080808;
    color: white;
}
h1, h2, p, label {
    color: white !important;
}
.stButton button {
    background: white;
    color: black;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

st.markdown(
    "<h1 style='text-align:center'>NOVA AI</h1>",
    unsafe_allow_html=True
)

st.caption("Your intelligent AI assistant")

MODEL = "Qwen/Qwen2.5-0.5B-Instruct"

mode = st.selectbox(
    "Choose your assistant",
    [
        "General Chat",
        "Study Assistant",
        "Coding Helper",
        "Writer",
        "Translator",
        "Ideas Generator",
        "Document Assistant"
    ]
)

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("Ask NOVA anything...")

if prompt:
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    token = st.secrets.get("HF_TOKEN", "")

    if not token:
        answer = "AI setup is incomplete. HF_TOKEN is missing."
    else:
        try:
            client = InferenceClient(
                model=MODEL,
                token=token
            )

            messages = [
                {
                    "role": "system",
                    "content": (
                        "You are NOVA AI. Understand Bangla, "
                        "Banglish and English. Answer naturally. "
                        "Remember conversation context. Help with "
                        "study, coding, writing and translation. "
                        "Be accurate and helpful. Current mode: "
                        + mode
                    )
                }
            ]

            messages += st.session_state.messages[-12:]

            response = client.chat_completion(
                messages=messages,
                max_tokens=700
            )

            answer = response.choices[0].message.content

        except Exception as error:
            answer = (
                "AI connection problem: "
                + str(error)[:300]
            )

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })

    with st.chat_message("assistant"):
        st.markdown(answer)

with st.sidebar:
    st.title("NOVA AI")
    st.write("FREE PLAN")
    st.write("PREMIUM - Coming Soon")

    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()
