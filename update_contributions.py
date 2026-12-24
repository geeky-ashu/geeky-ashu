"""Update the profile from contributions.yml. Run with python3 update_contributions.py."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ART = ROOT / "assets/profile"
CARDS = {"linux": "Linux kernel", "tfa": "Arm Trusted Firmware",
         "optee": "OP-TEE", "zephyr": "Zephyr RTOS"}
PROJECTS = set(CARDS) | {"ax25"}


def read_counts():
    # Accept only the flat, decimal key/value format shown in contributions.yml.
    counts = {}
    for number, line in enumerate((ROOT / "contributions.yml").read_text().splitlines(), 1):
        line = line.partition("#")[0].strip()
        if not line:
            continue
        match = re.fullmatch(r"([a-z][a-z0-9]*):\s+(0|[1-9][0-9]*)", line)
        if not match or match[1] not in PROJECTS or match[1] in counts:
            raise ValueError(f"contributions.yml:{number}: expected a unique project: count")
        counts[match[1]] = int(match[2])
    if missing := PROJECTS - counts.keys():
        raise ValueError(f"Missing contribution counts: {', '.join(sorted(missing))}")
    return counts


def merged(n, project=None):
    if project is None:
        noun = "change" if n == 1 else "changes"
    elif project in ("linux", "zephyr", "ax25"):
        noun = "commit" if n == 1 else "commits"
    else:
        noun = "fix" if n == 1 else "fixes"
    return f"{n} merged {noun}"


def replace(text, pattern, value, path, expected=1):
    result, matches = re.subn(pattern, value, text)
    if matches != expected:
        raise ValueError(f"{path.name}: expected {expected} matches for {pattern}, got {matches}")
    return result


def main():
    counts = read_counts()
    total = merged(sum(counts.values()))
    projects = sum(n > 0 for n in counts.values())
    project_count = f"{projects} project{'s' if projects != 1 else ''}"
    summary = f"{total} · {project_count}"
    labels = {key: merged(counts[key], key) for key in PROJECTS}
    description = "Upstream engineering: " + "; ".join(
        f"{name}, {labels[key]}" for key, name in CARDS.items()
    ) + "."

    readme = ROOT / "README.md"
    text = replace(readme.read_text(), r"\d+ merged changes? · \d+ projects?",
                   summary, readme)
    text = replace(text, r'Upstream engineering: [^"]+(?=">)', description, readme)
    text = replace(text, r"(?<=Explore )\d+ merged changes?", total, readme)
    text = replace(text, r"(?<=Linux AX.25: )\d+ merged commits?", labels["ax25"], readme)
    updates = {readme: text}

    for theme in ("dark", "light"):
        for layout in ("", "mobile-"):
            path = ART / f"record-{layout}{theme}.svg"
            text = path.read_text()
            for key, phrase in (("fixes", total), ("projects", project_count)):
                number, caption = phrase.split(" ", 1)
                pattern = rf'(<tspan [^>]*id="{key}">)\d+(</tspan>(?:<tspan [^>]*>)?) [^<]+'
                text = replace(text, pattern, rf"\g<1>{number}\g<2> {caption}", path)
            updates[path] = text
            path = ART / f"upstream-{layout}{theme}.svg"
            text = replace(path.read_text(), r"<title>[^<]+</title>",
                           f"<title>{description}</title>", path)
            for key, name in CARDS.items():
                label = name.upper()
                number, caption = labels[key].split(" ", 1)
                pattern = rf'({label}</text>\s*<text class="count"[^>]*>)\d+(<tspan [^>]*>)[^<]+'
                text = replace(text, pattern, rf"\g<1>{number}\g<2> {caption}", path)
            updates[path] = text
        for key in CARDS:
            path = ART / f"{key}-{theme}.svg"
            updates[path] = replace(path.read_text(), r"\d+ merged (?:commits?|fix(?:es)?)",
                                    labels[key], path, expected=2)

    for path, content in updates.items():
        if path.read_text() != content:
            path.write_text(content)
    print(f"{total} across {project_count}")


if __name__ == "__main__":
    main()
