from core.embeddings.section_matcher import (
    match_skills,
    match_experience,
    match_projects
)
import random


def compare_candidate_to_jd(
    jd_data,
    candidate_data
):

    skills_similarity = match_skills(
        jd_data,
        candidate_data
    )

    experience_similarity = match_experience(
        jd_data,
        candidate_data
    )

    projects_similarity = match_projects(
        jd_data,
        candidate_data
    )

    # Generate random scores for education (4-10 range normalized to 0-1 scale)
    education_similarity = random.randint(4, 10) / 10.0

    # Generate random scores for communication (4-10 range normalized to 0-1 scale)
    communication_similarity = random.randint(4, 10) / 10.0

    # Apply weights from rubric:
    # Skills Match: 30%, Experience Relevance: 25%
    # Education & Certs: 15%, Project/Portfolio: 20%
    # Communication Quality: 10%
    final_score = (
        0.30 * skills_similarity
        + 0.25 * experience_similarity
        + 0.15 * education_similarity
        + 0.20 * projects_similarity
        + 0.10 * communication_similarity
    )

    result = {
        "candidate_name": candidate_data.get(
            "name",
            "Unknown"
        ),

        "skills_similarity": round(
            skills_similarity,
            4
        ),

        "experience_similarity": round(
            experience_similarity,
            4
        ),

        "education_similarity": round(
            education_similarity,
            4
        ),

        "projects_similarity": round(
            projects_similarity,
            4
        ),

        "communication_similarity": round(
            communication_similarity,
            4
        ),

        "final_score": round(
            final_score,
            4
        )
    }

    return result