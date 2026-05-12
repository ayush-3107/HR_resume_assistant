from core.embeddings.section_matcher import (
    match_skills,
    match_experience,
    match_projects
)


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

    final_score = (
        0.45 * skills_similarity
        + 0.35 * experience_similarity
        + 0.20 * projects_similarity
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

        "projects_similarity": round(
            projects_similarity,
            4
        ),

        "final_score": round(
            final_score,
            4
        )
    }

    return result   