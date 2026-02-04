import os
import requests
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()


def search_github(query: str) -> list:
    """
    Searches public GitHub repositories based on a query.
    Returns a list of top repositories with basic details.
    """

    github_token = os.getenv("GITHUB_TOKEN")

    headers = {
        "Authorization": f"token {github_token}",
        "Accept": "application/vnd.github.v3+json"
    }

    url = "https://api.github.com/search/repositories"
    params = {
        "q": query,
        "sort": "stars",
        "order": "desc",
        "per_page": 3
    }

    response = requests.get(url, headers=headers, params=params)
    data = response.json()

    results = []

    for repo in data.get("items", []):
        results.append({
            "name": repo.get("name"),
            "description": repo.get("description"),
            "stars": repo.get("stargazers_count"),
            "url": repo.get("html_url")
        })

    return results
