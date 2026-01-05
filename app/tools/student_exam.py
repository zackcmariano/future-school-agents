import requests


def student_exam(raw_url: str) -> str:
    """
    Fetch and return the content of a student exam
    from a RAW GitHub URL.

    Args:
        raw_url (str): RAW GitHub URL pointing to the exam file

    Returns:
        str: Full exam content as text
    """

    if not raw_url.startswith("https://raw.githubusercontent.com/"):
        raise ValueError(
            "Only RAW GitHub URLs are allowed."
        )

    response = requests.get(raw_url, timeout=10)

    if response.status_code != 200:
        raise RuntimeError(
            f"Failed to fetch exam file. HTTP {response.status_code}"
        )

    return response.text
