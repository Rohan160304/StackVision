from app.scanner.github_scanner import detect_technologies

technologies = detect_technologies(
    "facebook",
    "react"
)

print(technologies)