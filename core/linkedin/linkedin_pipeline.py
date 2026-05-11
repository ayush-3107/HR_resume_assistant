import json

from core.linkedin.providers.provider_factory import (
    LinkedInProviderFactory
)

from core.linkedin.linkedin_structurer import (
    LinkedInStructurer
)

from utils.json_utils import save_json

from utils.cache_utils import (
    load_cached_profile,
    save_cached_profile
)


class LinkedInPipeline:

    def __init__(self):

        self.provider = (
            LinkedInProviderFactory
            .get_provider()
        )

        self.structurer = (
            LinkedInStructurer()
        )

    def run(
        self,
        linkedin_url: str
    ):

        # =========================
        # STEP 1 — CHECK CACHE
        # =========================

        cached_data = (
            load_cached_profile(
                linkedin_url
            )
        )

        if cached_data:

            print(
                "\n========== USING CACHED PROFILE ==========\n"
            )

            raw_profile = cached_data[
                "raw_response"
            ]

        else:

            print(
                "\n========== FETCHING FROM API ==========\n"
            )

            raw_profile = (
                self.provider.fetch_profile(
                    linkedin_url
                )
            )

            # save raw response
            save_cached_profile(
                linkedin_url,
                raw_profile
            )

            print(
                "\nRaw profile cached successfully.\n"
            )

        # =========================
        # HANDLE LIST RESPONSE
        # =========================

        if isinstance(raw_profile, list):

            if len(raw_profile) == 0:

                raise Exception(
                    "Empty LinkedIn profile response."
                )

            raw_profile = raw_profile[0]

        # =========================
        # DEBUG PRINT
        # =========================

        print(
            "\n========== RAW API RESPONSE ==========\n"
        )

        print(
            json.dumps(
                raw_profile,
                indent=2,
                ensure_ascii=False
            )
        )

        # =========================
        # STRUCTURE PROFILE
        # =========================

        structured_profile = (
            self.structurer.structure_profile(
                raw_profile
            )
        )

        # =========================
        # SAVE STRUCTURED PROFILE
        # =========================

        candidate_name = (
            structured_profile.get(
                "full_name"
            )
            or "unknown_candidate"
        )

        candidate_name = (
            candidate_name
            .replace(" ", "_")
            .lower()
        )

        output_path = (
            f"data/parsed_linkedin/"
            f"{candidate_name}.json"
        )

        save_json(
            structured_profile,
            output_path
        )

        print(
            f"\nLinkedIn profile saved at:\n"
            f"{output_path}"
        )

        return structured_profile