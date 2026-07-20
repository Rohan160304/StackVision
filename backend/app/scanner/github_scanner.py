import requests


def detect_technologies(owner: str, repo: str):
    url = f"https://api.github.com/repos/{owner}/{repo}/contents"

    response = requests.get(url)

    if response.status_code != 200:
        raise Exception("Repository not found")

    files = response.json()

    technologies = []

    file_names = [file["name"] for file in files]

    if "package.json" in file_names:
        technologies.append("Node.js")

    if "requirements.txt" in file_names:
        technologies.append("Python")

    if "pom.xml" in file_names:
        technologies.append("Spring Boot")

    if "Dockerfile" in file_names:
        technologies.append("Docker")

    if "docker-compose.yml" in file_names:
        technologies.append("Docker Compose")

    if "tsconfig.json" in file_names:
        technologies.append("TypeScript")

    if "tailwind.config.js" in file_names:
        technologies.append("Tailwind CSS")

    if "next.config.js" in file_names:
        technologies.append("Next.js")

    if "vite.config.js" in file_names:
        technologies.append("Vite")

    return technologies