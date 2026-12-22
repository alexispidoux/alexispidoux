
from pathlib import Path
from urllib.request import Request, urlopen
import json
import html

ROOT = Path(__file__).resolve().parent.parent
CARDS = ROOT / "cards"
USERNAME = "alexispidoux"


def fetch_json(url):
    request = Request(
        url,
        headers={
            "User-Agent": "Alexis-GitHub-Profile",
            "Accept": "application/vnd.github+json"
        }
    )

    with urlopen(request, timeout=15) as response:
        return json.loads(response.read().decode("utf-8"))


def get_github_stats():
    repos = fetch_json(
        f"https://api.github.com/users/{USERNAME}/repos?per_page=100&type=owner"
    )

    public_repos = [
        repo for repo in repos
        if not repo.get("fork", False)
    ]

    stars = sum(
        repo.get("stargazers_count", 0)
        for repo in public_repos
    )

    languages = {}

    for repo in public_repos:
        try:
            repo_languages = fetch_json(repo["languages_url"])

            for language, amount in repo_languages.items():
                languages[language] = (
                    languages.get(language, 0) + amount
                )
        except Exception:
            continue

    return len(public_repos), stars, languages


def render_statistics():
    CARDS.mkdir(exist_ok=True)

    repo_count, stars, languages = get_github_stats()

    total_bytes = sum(languages.values())

    top_languages = sorted(
        languages.items(),
        key=lambda item: item[1],
        reverse=True
    )[:5]

    language_rows = []

    for index, (language, amount) in enumerate(top_languages):
        y = 302 + index * 42
        percentage = (amount / total_bytes * 100) if total_bytes else 0
        bar_width = 480 * percentage / 100

        safe_language = html.escape(language)

        language_rows.append(f"""
        <text x="60" y="{y}" class="language">{safe_language}</text>

        <rect x="250" y="{y - 12}" width="480" height="7"
              rx="3.5" fill="#263B52"/>

        <rect x="250" y="{y - 12}" width="{bar_width:.2f}" height="7"
              rx="3.5" fill="#8CCBFF"/>

        <text x="755" y="{y}" class="percentage">
            {percentage:.1f}%
        </text>
        """)

    if not language_rows:
        language_rows.append("""
        <text x="60" y="302" class="language">
            No language data available
        </text>
        """)

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg"
        width="1000" height="530" viewBox="0 0 1000 530">

    <defs>
        <linearGradient id="background" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0%" stop-color="#101D2D"/>
            <stop offset="100%" stop-color="#172B40"/>
        </linearGradient>

        <linearGradient id="accent" x1="0" y1="0" x2="1" y2="0">
            <stop offset="0%" stop-color="#77BFFF"/>
            <stop offset="100%" stop-color="#B8E1FF"/>
        </linearGradient>

        <style>
            text {{
                font-family: -apple-system, BlinkMacSystemFont,
                'Segoe UI', sans-serif;
            }}

            .eyebrow {{
                fill: #8EA7BD;
                font-size: 11px;
                letter-spacing: 2.5px;
                font-weight: 600;
            }}

            .heading {{
                fill: #F3F8FC;
                font-size: 25px;
                font-weight: 600;
            }}

            .metric {{
                fill: #F5F9FC;
                font-size: 32px;
                font-weight: 600;
            }}

            .metric-label {{
                fill: #91A8BC;
                font-size: 12px;
                letter-spacing: 1.4px;
            }}

            .language {{
                fill: #DCEAF5;
                font-size: 14px;
                font-weight: 500;
            }}

            .percentage {{
                fill: #9EB7CB;
                font-size: 12px;
            }}
        </style>
    </defs>

    <rect width="1000" height="530" rx="20" fill="url(#background)"/>

    <circle cx="920" cy="50" r="115" fill="#8CCBFF" opacity="0.035"/>
    <circle cx="920" cy="50" r="75" fill="none"
            stroke="#8CCBFF" stroke-opacity="0.08"/>

    <text x="50" y="48" class="eyebrow">
        ALEXIS PIDOUX · GITHUB PROFILE
    </text>

    <text x="50" y="91" class="heading">
        Engineering overview
    </text>

    <rect x="50" y="111" width="900" height="1"
          fill="#38516A" opacity="0.7"/>

    <!-- METRICS -->

    <rect x="50" y="137" width="280" height="105"
          rx="12" fill="#1C3045" stroke="#30485F"/>

    <rect x="360" y="137" width="280" height="105"
          rx="12" fill="#1C3045" stroke="#30485F"/>

    <rect x="670" y="137" width="280" height="105"
          rx="12" fill="#1C3045" stroke="#30485F"/>

    <text x="75" y="184" class="metric">{repo_count:02d}</text>
    <text x="75" y="216" class="metric-label">PUBLIC PROJECTS</text>

    <text x="385" y="184" class="metric">{stars:02d}</text>
    <text x="385" y="216" class="metric-label">GITHUB STARS</text>

    <text x="695" y="184" class="metric">{len(languages):02d}</text>
    <text x="695" y="216" class="metric-label">LANGUAGES DETECTED</text>

    <!-- LANGUAGES -->

    <text x="50" y="279" class="eyebrow">
        TECHNOLOGY DISTRIBUTION
    </text>

    {''.join(language_rows)}

    <rect x="50" y="490" width="900" height="1"
          fill="#38516A" opacity="0.7"/>

    <text x="50" y="512"
          fill="#718DA5" font-size="10" letter-spacing="1.2">
        LIVE DATA · PUBLIC GITHUB REPOSITORIES · {USERNAME}
    </text>

    <rect x="908" y="505" width="42" height="3"
          rx="1.5" fill="url(#accent)"/>

    </svg>
    """

    output = CARDS / "statistics.svg"
    output.write_text(svg, encoding="utf-8")

    print("Statistics card generated.")
    print(f"Repositories: {repo_count}")
    print(f"Stars: {stars}")
    print(f"Languages: {len(languages)}")
    print(f"Output: {output}")


if __name__ == "__main__":
    render_statistics()
