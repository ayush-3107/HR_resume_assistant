import re

def extract_projects(project_text):

    lines = [
        line.strip()
        for line in project_text.split("\n")
        if line.strip()
    ]

    projects = []

    for line in lines:

        if "|" in line:

            parts = line.split("|")

            project_name = parts[0].strip()

            tech_stack = []

            if len(parts) > 1:
                tech_stack = [
                    tech.strip()
                    for tech in parts[1].split(",")
                ]

            projects.append({
                "project_name": project_name,
                "technologies": tech_stack
            })

    return projects