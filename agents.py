# agents.py
from openai import OpenAI

client = OpenAI()

# -------------------------------
# CAREER AGENT
# -------------------------------
def career_agent(user_input, conversation_history, last_artifact, edit_mode):
    if edit_mode:
        prompt = f"""
You are a career coach editing an existing career plan.

Existing plan:
{last_artifact}

User feedback:
{user_input}

Rules:
- Modify ONLY what the user asked for
- Keep the rest unchanged
- Be realistic and practical
"""
    else:
        prompt = f"""
You are a practical career coach.

Conversation:
{conversation_history}

Task:
- Ask missing questions if needed
- Otherwise generate a realistic 30/60/90 day plan
- Assume user may be working full-time
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a calm, realistic career coach."},
            {"role": "user", "content": prompt}
        ]
    )

    text = response.choices[0].message.content
    artifact = text if "30" in text or edit_mode else None
    return text, artifact


# -------------------------------
# RESUME AGENT
# -------------------------------
def resume_agent(user_input, conversation_history, last_artifact, edit_mode):
    if edit_mode:
        prompt = f"""
You are editing an existing resume.

Current resume:
{last_artifact}

User feedback:
{user_input}

Rules:
- Do NOT rewrite everything
- Apply only requested changes
- Keep structure intact
- Use '-' for bullets
"""
    else:
        prompt = f"""
You are a resume coach.

Conversation:
{conversation_history}

Task:
- Ask for missing info if needed
- Otherwise generate an ATS-friendly resume
- Use '-' for bullets
- No emojis or special characters
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are an expert resume coach."},
            {"role": "user", "content": prompt}
        ]
    )

    text = response.choices[0].message.content
    artifact = text if "-" in text or edit_mode else None
    return text, artifact
