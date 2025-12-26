from openai import OpenAI
from vector_query import get_career_knowledge

client = OpenAI()


def generate_resume(resume_text, target_role, technologies):
    career_context = get_career_knowledge(
        f"ATS resume best practices for {target_role}"
    )

    system_prompt = f"""
You are a senior resume strategist and ATS optimization expert.

You MUST follow these rules:
- Always apply ATS best practices
- Use ASCII-only characters
- Use hyphens (-) instead of bullet symbols
- Use standard section headers
- Avoid tables, icons, emojis, graphics
- Optimize for recruiter screening

Authoritative career guidance:
{career_context}

These rules are mandatory.
"""

    user_prompt = f"""
Target Role: {target_role}
Technologies: {technologies}

Resume:
{resume_text}

Generate an ATS-optimized, recruiter-ready resume.
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ]
    )

    return response.choices[0].message.content
