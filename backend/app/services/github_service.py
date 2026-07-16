import base64
import httpx

from app.services.tech_detector import detect_technologies

GITHUB_API = "https://api.github.com"


async def get_repository(owner: str, repo: str):
    url = f"{GITHUB_API}/repos/{owner}/{repo}"

    async with httpx.AsyncClient(follow_redirects=True) as client:
        response = await client.get(
            url,
            headers={
                "Accept": "application/vnd.github+json",
                "User-Agent": "StackVision",
            },
        )

    if response.status_code != 200:
        raise ValueError("Repository not found")

    return response.json()


async def get_repository_files(owner: str, repo: str):
    url = f"{GITHUB_API}/repos/{owner}/{repo}/git/trees/HEAD?recursive=1"

    async with httpx.AsyncClient(follow_redirects=True) as client:
        response = await client.get(
            url,
            headers={
                "Accept": "application/vnd.github+json",
                "User-Agent": "StackVision",
            },
        )

    if response.status_code != 200:
        raise ValueError("Unable to fetch repository files")

    data = response.json()

    return [
        item["path"]
        for item in data["tree"]
        if item["type"] == "blob"
    ]


async def get_file_content(owner: str, repo: str, path: str):
    url = f"{GITHUB_API}/repos/{owner}/{repo}/contents/{path}"

    async with httpx.AsyncClient(follow_redirects=True) as client:
        response = await client.get(
            url,
            headers={
                "Accept": "application/vnd.github+json",
                "User-Agent": "StackVision",
            },
        )

    if response.status_code != 200:
        return None

    data = response.json()

    if "content" not in data:
        return None

    return base64.b64decode(data["content"]).decode(
        "utf-8",
        errors="ignore",
    )


async def detect_repository_stack(owner: str, repo: str):
    files = await get_repository_files(owner, repo)

    package_json = None

    if "package.json" in files:
        package_json = await get_file_content(
            owner,
            repo,
            "package.json",
        )

    technologies = detect_technologies(
        files,
        package_json,
    )

    return {
        "repository": f"{owner}/{repo}",
        "files_scanned": len(files),
        "technologies": technologies,
    }