"""Refresh the profile from the public Marketplace catalog and GitHub releases."""

from datetime import datetime, timedelta, timezone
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


HISTORY = Path(".github/marketplace-history.json")
STAMP = "%Y-%m-%dT%H:%MZ"


def timeline(history, now, value):
    # Keep the latest reading per UTC eight-hour window, matching the workflow.
    for key in list(history):
        previous = datetime.strptime(key, STAMP)
        if previous.date() == now.date() and previous.hour // 8 == now.hour // 8:
            del history[key]
    history[now.strftime(STAMP)] = value
    return sorted((datetime.strptime(key, STAMP), count) for key, count in history.items()
                  if datetime.strptime(key, STAMP) >= now - timedelta(days=90))


def plot(metric, points, color, x, y):
    start, end = points[0][0], points[-1][0]
    low, high = min(v for _, v in points), max(v for _, v in points)
    if low == high:
        low = 0
    scale = max(1, high - low)
    span = max(1, (end - start).total_seconds())
    coords = [(8 + 324 * (t - start).total_seconds() / span, 110 - 52 * (v - low) / scale)
              for t, v in points]
    path = f"M8 {coords[0][1]:.2f}"
    for px, py in coords[1:]:
        path += f"H{px:.2f}V{py:.2f}" if metric == "stars" else f"L{px:.2f} {py:.2f}"
    stamp = "%b %-d · %H:%M UTC" if end - start < timedelta(days=2) else "%b %-d"
    icon = ("M10 1V14M4 8L10 14 16 8M1 14V19H19V14" if metric == "downloads" else
            "M10 1L13 7 20 8 15 13 16 20 10 17 4 20 5 13 0 8 7 7Z")
    title = "Release downloads" if metric == "downloads" else "GitHub stars"
    last = coords[-1][1]
    marks = "".join(f'<circle cx="{px:.2f}" cy="{py:.2f}" r="3"/>'
                    for px, py in coords[:-1]) if len(points) <= 16 else ""
    return f"""    <g transform="translate({x} {y})">
      <title>{title} · {start:{stamp}} to {end:{stamp}} · {points[0][1]:,} to {points[-1][1]:,}</title>
      <path transform="translate(2 11)" d="{icon}" fill="none" stroke="{color}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>
      <text x="32" y="26">{title}</text>
      <text x="340" y="32" font-size="34" font-weight="700" text-anchor="end" fill="{color}">{points[-1][1]:,}</text>
      <path d="M8 58H332M8 84H332M8 110H332" stroke="currentColor" opacity=".2" stroke-dasharray="3 5"/>
      <path d="{path}V120H8Z" fill="url(#{metric})"/>
      <path d="{path}" stroke="{color}" stroke-width="3" stroke-linejoin="round" fill="none"/>
      <g fill="{color}">{marks}
        <circle cx="332" cy="{last:.2f}" r="9" opacity=".2"/>
        <circle cx="332" cy="{last:.2f}" r="4"/>
        <text x="8" y="{coords[0][1]-9:.2f}" font-size="12">{points[0][1]:,}</text>
      </g>
      <g font-size="12" opacity=".85">
        <text x="0" y="140">{start:{stamp}}</text>
        <text x="340" y="140" text-anchor="end">{end:{stamp}}</text>
      </g>
    </g>"""


def card(rows, series, alt, light, compact):
    if light:
        bg, end, border, ink, teal, gold = (
            "#F5FBFF", "#DCEBFF", "#A9C6DF", "#162948", "#006D70", "#955300"
        )
    else:
        bg, end, border, ink, teal, gold = (
            "#0B1428", "#162948", "#344D70", "#E0EBFF", "#7BE6DC", "#FFCA72"
        )
    width = 390 if compact else 784
    top = 372 if compact else 212
    height = top + 48 + 28 * len(rows)
    peak = max(count or 0 for _, count, _ in rows) or 1
    bar = width - 280
    parts = [f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title">
  <title id="title">{alt}</title>
  <defs>
    <linearGradient id="panel" x2="100%" y2="45%">
      <stop stop-color="{bg}"/><stop offset="1" stop-color="{end}"/>
    </linearGradient>
    <linearGradient id="downloads" x2="0" y2="1">
      <stop stop-color="{teal}" stop-opacity=".32"/><stop offset="1" stop-color="{teal}" stop-opacity=".02"/>
    </linearGradient>
    <linearGradient id="stars" x2="0" y2="1">
      <stop stop-color="{gold}" stop-opacity=".32"/><stop offset="1" stop-color="{gold}" stop-opacity=".02"/>
    </linearGradient>
  </defs>
  <rect x=".5" y=".5" width="{width-1}" height="{height-1}" rx="14" fill="url(#panel)" stroke="{border}"/>
  <g font-family="Segoe UI, Ubuntu, sans-serif" font-size="14" font-weight="600" fill="{ink}" color="{ink}">
    <text x="25" y="31" font-size="18" fill="{teal}">Home Assistant Marketplace</text>
    <path stroke="{border}" d="M25 {top}H{width-25} {'M25 201H365' if compact else 'M392 50V193'}"/>
{plot("downloads", series["downloads"], teal, 25, 42)}
{plot("stars", series["stars"], gold, 25 if compact else 419, 202 if compact else 42)}
    <g font-size="12" opacity=".8" transform="translate(0 {top+21})">
      <text x="25">Project</text>
      <text x="{width-86}" text-anchor="end">Downloads</text>
      <text x="{width-25}" text-anchor="end">Stars</text>
    </g>"""]
    for i, (name, count, stars) in enumerate(rows):
        parts.append(f"""    <g transform="translate(0 {top+47+i*28})">
      <text x="25" font-size="{min(14, 143 // len(name))}">{name}</text>
      <rect x="135" y="-8" width="{bar}" height="6" rx="3" fill="{teal}" opacity=".15"/>
      <rect x="135" y="-8" width="{bar*(count or 0)/peak:.2f}" height="6" rx="3" fill="{teal}"/>
      <text x="{width-86}" text-anchor="end">{label(count)}</text>
      <text x="{width-25}" text-anchor="end" fill="{gold}">{stars:,}</text>
    </g>""")
    return "\n".join(parts) + "\n  </g>\n</svg>\n"


def render(projects):
    rows = [(name, downloads(name, entry),
             fetch(f"https://api.github.com/repos/{OWNER}/{name}")["stargazers_count"])
            for name, entry in projects.items()]
    if all(count is None for _, count, _ in rows):
        raise ValueError("No release counts available")
    rows.sort(key=lambda item: (item[1] is None, -(item[1] or 0), item[0]))
    total = sum(count or 0 for _, count, _ in rows)
    stars = sum(value for _, _, value in rows)
    # Initial downloads from 6c74912 and 2fdf9d7. Earlier stars reconstructed
    # from RoomCall creation and current stargazers' starred_at timestamps.
    history = json.loads(HISTORY.read_text())
    now = datetime.now(timezone.utc).replace(tzinfo=None, second=0, microsecond=0)
    series = {key: timeline(history[key], now, value)
              for key, value in (("downloads", total), ("stars", stars))}
    summary = ", ".join(f"{name} {label(count)} downloads and {value} stars"
                        for name, count, value in rows)
    alt = (f"Home Assistant Marketplace · {total:,} release downloads including updates "
           f"and direct downloads, {stars:,} GitHub stars. {summary}.")
    lines = ['<p align="center">', '  <picture>']
    for compact in (True, False):
        for light in (True, False):
            suffix = ("-mobile" if compact else "") + ("-light" if light else "")
            path = Path(f"assets/marketplace{suffix}.svg")
            path.write_text(card(rows, series, alt, light, compact))
            media = []
            if compact:
                media.append("(max-width: 680px)")
            if light:
                media.append("(prefers-color-scheme: light)")
            if media:
                lines.append(f'    <source media="{" and ".join(media)}" srcset="./{path}" />')
            else:
                lines.append(f'    <img src="./{path}" alt="{alt}" />')
    HISTORY.write_text(json.dumps(history, indent=2) + "\n")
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
