# app.py
import streamlit as st
from agents import career_agent, resume_agent

st.info(
    "You can say things like: "
    "'make it more technical', "
    "'add more impact', "
    "'this sounds too generic', "
    "'rewrite this for senior roles'"
)


st.set_page_config(page_title="Career AI Coach", layout="centered")
st.title("💼 Career AI Coach")
st.caption("A conversational career & resume coach")

# -------------------------------
# Session State
# -------------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

if "mode" not in st.session_state:
    st.session_state.mode = None  # career / resume

if "last_artifact" not in st.session_state:
    st.session_state.last_artifact = None

if "artifact_type" not in st.session_state:
    st.session_state.artifact_type = None

# -------------------------------
# Helpers
# -------------------------------
def route_intent(text):
    t = text.lower()
    if "resume" in t or "cv" in t:
        return "resume"
    if "career" in t or "job" in t or "plan" in t:
        return "career"
    return "career"

def is_edit_request(text):
    keywords = [
        "change", "modify", "rewrite", "improve",
        "make it", "add", "remove", "shorten",
        "expand", "too generic", "too long",
        "more impact", "senior", "technical"
    ]
    return any(k in text.lower() for k in keywords)

# -------------------------------
# Render chat history
# -------------------------------
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# -------------------------------
# Chat input
# -------------------------------
user_input = st.chat_input("Tell me what you want to work on")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})

    with st.chat_message("user"):
        st.markdown(user_input)

    # Decide mode once
    if st.session_state.mode is None:
        st.session_state.mode = route_intent(user_input)

    # Decide if edit or generate
    edit_mode = (
        st.session_state.last_artifact is not None
        and is_edit_request(user_input)
    )

    with st.chat_message("assistant"):
        if st.session_state.mode == "career":
            response, artifact = career_agent(
                user_input=user_input,
                conversation_history=st.session_state.messages,
                last_artifact=st.session_state.last_artifact,
                edit_mode=edit_mode
            )
            st.session_state.artifact_type = "career_plan"

        else:
            response, artifact = resume_agent(
                user_input=user_input,
                conversation_history=st.session_state.messages,
                last_artifact=st.session_state.last_artifact,
                edit_mode=edit_mode
            )
            st.session_state.artifact_type = "resume"

        st.markdown(response)

    # Save response
    st.session_state.messages.append({"role": "assistant", "content": response})

    # Save artifact if generated/edited
    if artifact:
        st.session_state.last_artifact = artifact
