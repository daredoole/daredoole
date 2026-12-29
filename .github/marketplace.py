"""Refresh the profile from the public Marketplace catalog and GitHub releases."""

import json
import os
from pathlib import Path
import re
from urllib.request import Request, urlopen

OWNER = "daredoole"
START = "<!-- marketplace:start -->"
END = "<!-- marketplace:end -->"


def fetch(url):
    request = Request(url, headers={"User-Agent": "daredoole-profile/1.0"})
    if url.startswith("https://api.github.com/") and (token := os.getenv("GH_TOKEN")):
        request.add_header("Authorization", f"Bearer {token}")
    with urlopen(request, timeout=30) as response:
        return json.load(response)


def catalog():
    projects = {}
    for category in ("integration", "plugin", "theme", "template"):
        entries = fetch(f"https://data-v2.hacs.xyz/{category}/data.json")
        if not entries:
            raise ValueError(f"Empty {category} catalog")
        for entry in entries.values():
            owner, name = entry["full_name"].split("/")
            if owner.lower() == OWNER and re.fullmatch(r"[\w.-]+", name):
                projects[name] = entry
    if not projects:
        raise ValueError("No Marketplace projects found")
    return projects


def downloads(name, entry):
    # Count integration packages only, excluding APKs, checksums and helper files.
    domain = entry.get("domain")
    if not domain:
        return None
    package = re.compile(re.escape(domain) + r"(?:-v?\d[\w.+-]*)?\.zip", re.I)
    page = 1
    counts = []
    while True:
        releases = fetch(
            f"https://api.github.com/repos/{OWNER}/{name}/releases?per_page=100&page={page}"
        )
        for release in releases:
            if not release["draft"]:
                counts.extend(
                    asset["download_count"] for asset in release["assets"]
                    if package.fullmatch(asset["name"])
                )
        if len(releases) < 100:
            return sum(counts) if counts else None
        page += 1


def render(projects):
    counts = {name: downloads(name, entry) for name, entry in projects.items()}
    if all(count is None for count in counts.values()):
        raise ValueError("No release ZIP counts available")
    total = sum(count or 0 for count in counts.values())
    links = []
    for name in sorted(counts, key=lambda name: (-(counts[name] or 0), name)):
        count = counts[name]
        label = f"**{count:,}**" if count is not None else "unreported"
        links.append(f"[{name}](https://github.com/{OWNER}/{name}/releases) {label}")

    return "\n\n".join([
        "## Home Assistant Marketplace",
        f"My integrations have **{total:,} downloads** across all releases, including updates and direct GitHub downloads.",
        " | ".join(links),
    ])


if __name__ == "__main__":
    readme = Path("README.md")
    original = readme.read_text()
    if original.count(START) != 1 or original.count(END) != 1:
        raise ValueError("Expected one Marketplace section")
    before, remainder = original.split(START)
    _, after = remainder.split(END)
    section = render(catalog())
    readme.write_text(f"{before}{START}\n\n{section}\n\n{END}{after}")
