import json


def detect_technologies(files: list[str], package_json=None):
    technologies = []

    file_set = {f.lower() for f in files}

    if "package.json" in file_set:
        technologies.append("Node.js")

    if package_json:
        try:
            package = json.loads(package_json)

            dependencies = {}

            dependencies.update(
                package.get("dependencies", {})
            )

            dependencies.update(
                package.get("devDependencies", {})
            )

            if "react" in dependencies:
                technologies.append("React")

            if "next" in dependencies:
                technologies.append("Next.js")

            if "vue" in dependencies:
                technologies.append("Vue")

            if "@angular/core" in dependencies:
                technologies.append("Angular")

            if "express" in dependencies:
                technologies.append("Express")

            if "tailwindcss" in dependencies:
                technologies.append("Tailwind CSS")

            if "vite" in dependencies:
                technologies.append("Vite")

            if "typescript" in dependencies:
                technologies.append("TypeScript")

        except Exception:
            pass

    return technologies