from core.embeddings.embedding_generator import (
    generate_embedding
)

from core.embeddings.semantic_similarity import (
    compute_similarity
)


def match_skills(
    jd_data,
    candidate_data
):

    jd_skills = " ".join(
        jd_data.get("skills", [])
    )

    candidate_skills = " ".join(
        candidate_data.get("skills", [])
    )

    jd_embedding = generate_embedding(
        jd_skills
    )

    candidate_embedding = generate_embedding(
        candidate_skills
    )

    similarity = compute_similarity(
        jd_embedding,
        candidate_embedding
    )

    return similarity


def match_experience(
    jd_data,
    candidate_data
):

    jd_exp = " ".join(
        jd_data.get(
            "responsibilities",
            []
        )
    )

    candidate_exp = []

    for exp in candidate_data.get(
        "experience",
        []
    ):

        role = exp.get("role", "")

        desc = " ".join(
            exp.get("description", [])
        )

        candidate_exp.append(
            f"{role} {desc}"
        )

    candidate_exp_text = " ".join(
        candidate_exp
    )

    jd_embedding = generate_embedding(
        jd_exp
    )

    candidate_embedding = generate_embedding(
        candidate_exp_text
    )

    similarity = compute_similarity(
        jd_embedding,
        candidate_embedding
    )

    return similarity


def match_projects(
    jd_data,
    candidate_data
):

    jd_skills = " ".join(
        jd_data.get("skills", [])
    )

    projects = []

    for proj in candidate_data.get(
        "projects",
        []
    ):

        name = proj.get(
            "project_name",
            ""
        )

        tech = " ".join(
            proj.get(
                "technologies",
                []
            )
        )

        projects.append(
            f"{name} {tech}"
        )

    projects_text = " ".join(projects)

    jd_embedding = generate_embedding(
        jd_skills
    )

    candidate_embedding = generate_embedding(
        projects_text
    )

    similarity = compute_similarity(
        jd_embedding,
        candidate_embedding
    )

    return similarity