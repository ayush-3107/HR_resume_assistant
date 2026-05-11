from core.linkedin.linkedin_schema import (
    LinkedInProfile
)


class LinkedInStructurer:

    def structure_profile(
        self,
        raw_data: dict
    ):

        # =========================
        # EXPERIENCE
        # =========================

        experiences = []

        for exp in raw_data.get(
            "experience",
            []
        ):

            company = (
                exp.get("company_name")
                or ""
            )

            role = (
                exp.get("position")
                or ""
            )

            duration = (
                exp.get("duration")
                or ""
            )

            exp_text = (
                f"{role} at {company} "
                f"{duration}"
            ).strip()

            if exp_text:

                experiences.append(
                    exp_text
                )

        # =========================
        # EDUCATION
        # =========================

        education = []

        for edu in raw_data.get(
            "education",
            []
        ):

            college = (
                edu.get("college_name")
                or "Unknown College"
            )

            start = (
                edu.get("starts_at")
                or ""
            )

            end = (
                edu.get("ends_at")
                or ""
            )

            edu_text = (
                f"{college} "
                f"({start}-{end})"
            ).strip()

            education.append(
                edu_text
            )

        # =========================
        # CERTIFICATIONS
        # =========================

        certifications = []

        for cert in raw_data.get(
            "certification",
            []
        ):

            cert_name = cert.get(
                "certification"
            )

            if cert_name:

                certifications.append(
                    cert_name
                )

        # =========================
        # PROJECTS
        # =========================

        projects = []

        for proj in raw_data.get(
            "projects",
            []
        ):

            title = proj.get(
                "title"
            )

            if title:

                projects.append(
                    title
                )

        # =========================
        # SKILLS
        # =========================
        #
        # Placeholder for now.
        # AI extraction layer later.
        #
        # =========================

        skills = []

        # =========================
        # SUMMARY
        # =========================

        summary = raw_data.get(
            "about",
            ""
        )

        # =========================
        # CREATE PROFILE
        # =========================

        structured = LinkedInProfile(

            full_name=raw_data.get(
                "fullName",
                ""
            ),

            headline=raw_data.get(
                "headline",
                ""
            ),

            skills=skills,

            experiences=experiences,

            education=education,

            certifications=certifications,

            projects=projects,

            summary=summary
        )

        return structured.model_dump()