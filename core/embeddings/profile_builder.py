def build_jd_profile(jd_data):

    role = jd_data.get("role", "")

    skills = ", ".join(
        jd_data.get("skills", [])
    )

    responsibilities = " ".join(
        jd_data.get("responsibilities", [])
    )

    experience = jd_data.get(
        "experience",
        ""
    )

    education = jd_data.get(
        "education",
        ""
    )

    profile = f"""
    Role: {role}

    Required Skills:
    {skills}

    Responsibilities:
    {responsibilities}

    Experience Required:
    {experience}

    Education:
    {education}
    """

    return profile.strip()

def build_candidate_profiles(candidate):

    skills_profile = " ".join(
        candidate.get("skills", [])
    )

    experience_profile = " ".join([

        (
            exp.get("role", "")
            + " "
            + exp.get("company", "")
            + " "
            + " ".join(
                exp.get("description", [])
            )

        )

        for exp in candidate.get(
            "experience",
            []
        )
    ])

    projects_profile = " ".join([

        (
            proj.get(
                "project_name",
                ""
            )
            + " "
            + " ".join(
                proj.get(
                    "technologies",
                    []
                )
            )

        )

        for proj in candidate.get(
            "projects",
            []
        )
    ])

    return {
        "candidate_name": candidate.get(
            "name",
            "Unknown"
        ),

        "skills_profile": skills_profile,

        "experience_profile": experience_profile,

        "projects_profile": projects_profile
    }