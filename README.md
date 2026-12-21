# Auto Trend Project Builder

A zero-cost Python CLI automation tool that discovers trending tech topics, scaffolds a ready-to-run project repository, and publishes it to GitHub **only after your permission**.

```text
Hacker News Trends  -->  Topic Selection  -->  Project Scaffold  -->  Permission (Y/N)  -->  GitHub Repo Live
```

---

## Features

- **Live Trend Discovery**: Fetches the top 5 trending stories from the free Hacker News Firebase API (no API key required), with offline fallback topics if the network is unavailable.
- **Interactive Topic Selection**: Choose any trending topic and optionally provide a custom project name.
- **Safe Project Scaffolding**: Generates `main.py`, `README.md`, `requirements.txt`, and `.gitignore` inside a sanitized, collision-safe folder name.
- **Permission-Based GitHub Upload**: Initializes a local Git repository, commits the files, and creates/pushes a public GitHub repository using the GitHub CLI (`gh`) only when you confirm (`Y`).
- **Sample Output Repo**: [lakshya0-coder/brain-adapts-to-robotic](https://github.com/lakshya0-coder/brain-adapts-to-robotic) — built using this tool and inspired by Cambridge University's *"Third Thumb"* study.

---

## Prerequisites

- **Python 3.8+**
- **Git**
- **GitHub CLI (`gh`)** installed and authenticated

```bash
pip install -r requirements.txt
gh auth login
gh auth setup-git
```

---

## How to Run

```bash
git clone https://github.com/lakshya0-coder/auto-trend-project-builder.git
cd auto-trend-project-builder
python3 auto_builder.py
```

### Workflow

1. Fetches today's top 5 trending topics from Hacker News.
2. You pick a topic number (`1–5`).
3. You enter a project name (or press Enter to auto-generate one).
4. The builder creates a new project folder with starter files.
5. It asks whether to upload the project to GitHub (`Y / N`).
6. If you choose `Y`, it creates a public repo under your GitHub account and pushes the code automatically.

---

## Tech Stack

- **Python 3** (`os`, `re`, `shutil`, `subprocess`)
- **Requests** (Hacker News API integration)
- **Git & GitHub CLI (`gh`)** (automated repo creation & deployment)

---

## Future Scope

- Integrate an LLM to generate topic-specific project logic and READMEs automatically.
- Add **Daily Auto Mode** via cron/scheduler to suggest a trending project idea every morning.
- Auto-generate terminal demo screenshots (`demo.png`) for each scaffolded repository.

---

*Built to turn daily tech trends into real, shippable GitHub projects.*
