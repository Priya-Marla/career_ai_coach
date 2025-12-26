# career_ai_coach

steps to execute:

conda activate career_ai
streamlit run app.py

🧠 High-level flow (don’t skip this)

You collect career knowledge (ATS rules, resume trends, recruiter advice)

You store it in a vector database

When user asks something:

Find the most relevant career knowledge

Inject it into the prompt

LLM answers using that knowledge

This gives you:

ATS-aware resumes

Industry-aligned advice

Less hallucination

Much more “expert” feel

🟢 OPTION 1 (RECOMMENDED): Controlled link ingestion

You manually choose trusted links, fetch them, clean them, and store them.

✔ Stable
✔ Predictable
✔ No scraping chaos
✔ Perfect for ATS + resume knowledge




A career knowledge vector database that:

Loads trusted career content (from links)

Converts it to embeddings

Stores it locally

Is queried automatically whenever resume work happens
