def detect_technologies(files: list[str]) -> list[str]:
    technologies = []

    file_set = {file.lower() for file in files}

    if "package.json" in file_set:
        technologies.append("Node.js")

    if "requirements.txt" in file_set:
        technologies.append("Python")

    if "dockerfile" in file_set:
        technologies.append("Docker")

    if "pom.xml" in file_set:
        technologies.append("Spring Boot")

    if "go.mod" in file_set:
        technologies.append("Go")

    if "cargo.toml" in file_set:
        technologies.append("Rust")

    if "vite.config.js" in file_set:
        technologies.append("Vite")

    if "tailwind.config.js" in file_set:
        technologies.append("Tailwind CSS")

    if "next.config.js" in file_set:
        technologies.append("Next.js")

    if "tsconfig.json" in file_set:
        technologies.append("TypeScript")

    if ".github" in file_set:
        technologies.append("GitHub Actions")

    return list(set(technologies))