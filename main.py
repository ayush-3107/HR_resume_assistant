import os

from core.jd_parser.parser_pipeline import (
    JDParserPipeline
)

# future imports
# from core.resume_parser.resume_pipeline import ResumePipeline

from core.linkedin.linkedin_pipeline import (
    LinkedInPipeline
)


class RecruitmentAgent:

    def __init__(self):

        self.jd_parser = JDParserPipeline()

        # future modules
        # self.resume_parser = ResumePipeline()

        self.linkedin_parser = LinkedInPipeline()

    def show_menu(self):

        print("\n========== AI RECRUITMENT AGENT ==========\n")

        print("Select an action:\n")

        print("1. Parse Job Description (PDF)")
        print("2. Parse Resume (Coming Soon)")
        print("3. Parse LinkedIn Profile")
        print("4. Candidate Ranking (Coming Soon)")
        print("5. Exit")

    def parse_jd(self):

        print("\n========== JD PARSING ==========\n")

        jd_folder = "data/uploaded_jd"

        # find all pdf files
        pdf_files = [
            f for f in os.listdir(jd_folder)
            if f.endswith(".pdf")
        ]

        if not pdf_files:

            print(
                "\nNo JD PDFs found in "
                "data/uploaded_jd/\n"
            )

            return

        print("Available JD Files:\n")

        for idx, file_name in enumerate(
            pdf_files,
            start=1
        ):

            print(f"{idx}. {file_name}")

        choice = input(
            "\nSelect JD file number: "
        ).strip()

        try:

            choice = int(choice)

            selected_file = pdf_files[
                choice - 1
            ]

            pdf_path = os.path.join(
                jd_folder,
                selected_file
            )

            print(
                f"\nProcessing: {selected_file}\n"
            )

            result = self.jd_parser.run(
                pdf_path
            )

            print(
                "\n========== STRUCTURED JD ==========\n"
            )

            print(result)

        except (ValueError, IndexError):

            print(
                "\nInvalid file selection.\n"
            )

        except Exception as e:

            print(
                f"\nJD Parsing Failed: {str(e)}"
            )

    def parse_linkedin(self):

        print(
            "\n========== LINKEDIN PARSING ==========\n"
        )

        linkedin_url = input(
            "Enter LinkedIn profile URL: "
        ).strip()

        try:

            result = self.linkedin_parser.run(
                linkedin_url
            )

            print(
                "\n========== STRUCTURED LINKEDIN PROFILE ==========\n"
            )

            print(result)

        except Exception as e:

            print(
                f"\nLinkedIn Parsing Failed: {str(e)}"
            )

    def run(self):

        while True:

            self.show_menu()

            choice = input(
                "\nEnter your choice: "
            ).strip()

            if choice == "1":

                self.parse_jd()

            elif choice == "2":

                print(
                    "\nResume parser "
                    "coming soon.\n"
                )

            elif choice == "3":

                self.parse_linkedin()

            elif choice == "4":

                print(
                    "\nCandidate ranking "
                    "coming soon.\n"
                )

            elif choice == "5":

                print(
                    "\nExiting Recruitment Agent...\n"
                )

                break

            else:

                print(
                    "\nInvalid choice. "
                    "Please try again.\n"
                )


def main():

    agent = RecruitmentAgent()

    agent.run()


if __name__ == "__main__":

    main()