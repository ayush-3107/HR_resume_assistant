import json
import hashlib
import os


def generate_profile_cache_key(
    linkedin_url: str
) -> str:

    """
    Generate deterministic cache key
    from LinkedIn URL.
    """

    return hashlib.md5(
        linkedin_url.encode()
    ).hexdigest()


def get_cache_path(
    linkedin_url: str
) -> str:

    cache_key = generate_profile_cache_key(
        linkedin_url
    )

    return (
        f"data/raw_linkedin_profiles/"
        f"{cache_key}.json"
    )


def load_cached_profile(
    linkedin_url: str
):

    cache_path = get_cache_path(
        linkedin_url
    )

    if not os.path.exists(
        cache_path
    ):

        return None

    with open(
        cache_path,
        "r",
        encoding="utf-8"
    ) as f:

        return json.load(f)


def save_cached_profile(
    linkedin_url: str,
    raw_response: dict
):

    cache_path = get_cache_path(
        linkedin_url
    )

    os.makedirs(
        os.path.dirname(cache_path),
        exist_ok=True
    )

    payload = {
        "profile_url": linkedin_url,
        "raw_response": raw_response
    }

    with open(
        cache_path,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            payload,
            f,
            indent=4,
            ensure_ascii=False
        )