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
                projects[name] = {**entry, "category": category}
    if not projects:
        raise ValueError("No Marketplace projects found")
    return projects


def downloads(name, entry):
    # Match the published package, excluding unrelated assets like APKs and checksums.
    extensions = {
        "integration": "zip",
        "plugin": "js|zip",
        "theme": "yaml|yml|zip",
        "template": "jinja|jinja2|zip",
    }
    stems = {name, entry.get("domain") or name}
    names = "|".join(re.escape(stem.replace("_", "-")).replace(r"\-", "[-_]") for stem in sorted(stems))
    suffix = extensions[entry["category"]]
    package = re.compile(rf"(?:{names})(?:-v?\d[\w.+-]*)?\.(?:{suffix})", re.I)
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


def label(value):
    return "—" if value is None else f"{value:,}"


def card(rows, total, light, compact):
    if light:
        bg, end, border, ink, teal, blue = (
            "#F5FBFF", "#DCEBFF", "#A9C6DF", "#162948", "#006D70", "#435CCA"
        )
    else:
        bg, end, border, ink, teal, blue = (
            "#0B1428", "#162948", "#344D70", "#E0EBFF", "#7BE6DC", "#91AAFF"
        )
    width = 390 if compact else 784
    chart_height = max(128, 32 * len(rows) + 32)
    height = chart_height + (108 if compact else 0)
    left = 25 if compact else 420
    top = height - chart_height + (chart_height - 32 * len(rows)) // 2 + 16
    center = 58 if compact else height // 2
    peak = max(value or 0 for _, value in rows) or 1
    total_size = min(40, 215 // len(f"{total:,}"))
    parts = [f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title">
  <title id="title">Home Assistant Marketplace · {total:,} release downloads including updates and direct downloads</title>
  <defs>
    <linearGradient id="panel" x2="100%" y2="45%">
      <stop stop-color="{bg}"/><stop offset="1" stop-color="{end}"/>
    </linearGradient>
    <linearGradient id="bar">
      <stop stop-color="{blue}"/><stop offset="1" stop-color="{teal}"/>
    </linearGradient>
  </defs>
  <rect x=".5" y=".5" width="{width-1}" height="{height-1}" rx="14" fill="url(#panel)" stroke="{border}"/>
  <g font-family="Segoe UI, Ubuntu, sans-serif" font-size="14" font-weight="600" fill="{ink}">
    <text x="25" y="{center-25}" font-size="18" fill="{teal}">Home Assistant Marketplace</text>
    <text x="24" y="{center+29}"><tspan font-size="{total_size}" font-weight="700">{total:,}</tspan><tspan dx="12">release downloads</tspan></text>
    <g transform="translate(329 {center-11})" stroke="{blue}" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round" fill="none">
      <path d="M0 18 20 0l20 18v22H0Z M20 40V16m0 15-10-8m10 8 10-8"/>
      <g fill="{bg}"><circle cx="20" cy="15" r="3"/><circle cx="10" cy="22" r="3"/><circle cx="30" cy="22" r="3"/></g>
    </g>"""]
    if compact:
        parts.append(f'    <path stroke="{border}" d="M25 108H365"/>')
    else:
        parts.append(f'    <path stroke="{border}" d="M392 22V{height-22}"/>')
    for i, (name, value) in enumerate(rows):
        y = top + i * 32
        size = min(14, 165 // len(name))
        parts.append(f"""    <g transform="translate({left} {y})">
      <text y="5" font-size="{size}">{name}</text>
      <rect x="116" y="-4" width="162" height="8" rx="4" fill="{blue}" opacity=".15"/>
      <rect x="116" y="-4" width="{162 * (value or 0) / peak:.2f}" height="8" rx="4" fill="url(#bar)"/>
      <text x="339" y="5" text-anchor="end">{label(value)}</text>
    </g>""")
    return "\n".join(parts) + "\n  </g>\n</svg>\n"


def render(projects):
    rows = [(name, downloads(name, entry)) for name, entry in projects.items()]
    if all(count is None for _, count in rows):
        raise ValueError("No release counts available")
    rows.sort(key=lambda item: (item[1] is None, -(item[1] or 0), item[0]))
    total = sum(count or 0 for _, count in rows)
    summary = ", ".join(f"{name} {label(count)}" for name, count in rows)
    alt = f"Home Assistant Marketplace · {total:,} release downloads including updates and direct downloads. {summary}."
    lines = ['<p align="center">', '  <picture>']
    for compact in (True, False):
        for light in (True, False):
            suffix = ("-mobile" if compact else "") + ("-light" if light else "")
            path = Path(f"assets/marketplace{suffix}.svg")
            path.write_text(card(rows, total, light, compact))
            media = []
            if compact:
                media.append("(max-width: 680px)")
            if light:
                media.append("(prefers-color-scheme: light)")
            if media:
                lines.append(f'    <source media="{" and ".join(media)}" srcset="./{path}" />')
            else:
                lines.append(f'    <img src="./{path}" alt="{alt}" />')
    return "\n".join(lines + ["  </picture>", "</p>"])


if __name__ == "__main__":
    readme = Path("README.md")
    original = readme.read_text()
    if original.count(START) != 1 or original.count(END) != 1:
        raise ValueError("Expected one Marketplace section")
    before, remainder = original.split(START)
    _, after = remainder.split(END)
    section = render(catalog())
    readme.write_text(f"{before}{START}\n\n{section}\n\n{END}{after}")
