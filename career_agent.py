"""career_agent.py

Small CareerAgent stub to generate career plans or recommend roles.
"""
from typing import List, Dict


class CareerAgent:
    """Simple career planning helper.

    Methods
    -------
    recommend_roles(skills: List[str]) -> List[Dict]
        Return a list of recommended roles given a skillset.

    plan_career(current_title: str, target_title: str) -> Dict
        Produce a minimal step plan between titles (placeholder logic).
    """

    def __init__(self):
        pass

    def recommend_roles(self, skills: List[str]) -> List[Dict]:
        """Return simple role recommendations based on skills.

        This is a placeholder mapping — replace with ML or vector search.
        """
        role_db = [
            {"role": "Data Scientist", "required": ["python", "machine learning", "sql"]},
            {"role": "Data Analyst", "required": ["sql", "data analysis"]},
            {"role": "ML Engineer", "required": ["python", "machine learning", "project management"]},
        ]
        recommendations = []
        lower_skills = {s.lower() for s in skills}
        for r in role_db:
            score = len(set(r["required"]) & lower_skills)
            recommendations.append({"role": r["role"], "match_score": score})
        recommendations.sort(key=lambda x: x["match_score"], reverse=True)
        return recommendations

    def plan_career(self, current_title: str, target_title: str) -> Dict:
        """Produce a tiny, example plan between current and target titles.

        This is naive and deterministic; replace with personalized planning logic.
        """
        return {
            "current": current_title,
            "target": target_title,
            "steps": [
                "Assess current skills",
                "Identify gaps",
                "Take 2-3 projects to demonstrate skills",
                "Apply to mid-level roles or internal transitions",
            ],
        }
