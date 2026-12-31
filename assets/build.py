"""Generate the profile README's SVG cards and flow diagram.

The flow diagram is split into a rail and one image per tool so each tool links to
its repository; GitHub shows SVGs as images, so links inside one SVG do nothing.

Run from the repository root with python3 assets/build.py.
Writes assets/<name>.svg (light) and assets/dark/<name>.svg (dark), the flow block
of README.md between its flow:begin and flow:end markers, and the <picture> of each
card in README.md. The alt text repeats the card's text, and the fixed width
makes the cards stack on a phone instead of shrinking.

Text in an image cannot be selected, so a card that shows an install command is a table with
the command as text between two images, the description (<name>.svg) and the chips
(<name>-chips.svg). Two such cards in a row float left and right, so they stack on a phone.

Cards named in WIDE fill the row on a wide window and use the normal card elsewhere.
Cards in FEATURED are highlighted and show the parts they join and the result. Cards in
HIGHLIGHTED are normal cards in the highlight colours.
Section dividers (assets/section/) hold the space above each heading, because GitHub
removes custom CSS. They are narrower than a phone, so they never shrink.
"""
import re
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).parent
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"

THEMES = {
    "light": dict(bg="#ffffff", border="#d1d9e0", text="#1f2328", muted="#59636e",
                  accent="#0F6378", chip="#e6f2f4", code="#f6f8fa"),
    "dark": dict(bg="#0d1117", border="#3d444d", text="#f0f6fc", muted="#9198a1",
                 accent="#4fb3c4", chip="#10303a", code="#151b23"),
}

TOOLS = {
    "homenet": ("Architecture blueprint of homenet, an agent context harness for a human operator, "
                "with seven diagrams and two recorded demos. Not publicly available.",
                "jacob-adm.github.io/homenet-blueprint", ["architecture", "diagrams", "video"]),
    "glassbox": ("Reports what an agent started from your terminal can read, what it leaves "
                 "behind, and what it does while it runs. macOS and Linux.",
                 "brew install jacob-adm/tap/glassbox", ["gate", "JSON", "Rust"]),
    "workstation": ("Hardened, reproducible environment for running coding agents, with supply-chain "
                    "quarantine, credential and worktree isolation, and a supervised task queue.",
                    "github.com/jacob-adm/ai-automation-engineer-workstation", ["Ubuntu", "macOS", "shell", "Rust"]),
    "harness-2609": ("Coding agent harness built from the 18 recommendations of arXiv "
                     "2609.00006, each traced to a test, four with a stated deviation. Independent and unofficial.",
                     'h2609 --check "make test" "Fix the failing test"', ["sandbox", "MCP", "ACP"]),
    "harness2": ("Google Research framework that refines an agent's harness for each task. My pull request "
                 "removes listed API keys and host tokens from agent subprocesses.",
                 "google-research/harness2 pull request 37", ["contributor", "merged", "Python"]),
    "git-surface": ("Flags agent branches that change what runs or is trusted, such as CLAUDE.md, AGENTS.md, .mcp.json, hooks, workflows and lockfiles.",
        "pip install git-surface", ["CI recipe", "agent configs", "JSON"]),
    "git-overlap": ("Shows which parallel agent branches will conflict before any merge, including uncommitted work in agent worktrees.",
        "pip install git-overlap", ["parallel agents", "worktrees", "JSON"]),
    "trust-path": ("Finds where issue or pull request text, or fork code, can reach a secret, a publishing token, a write permission or an AI agent action in GitHub Actions.",
        "pip install trust-path", ["CI recipe", "agent actions", "JSON"]),
    "pr-merge-audit": ("Merge-tests a batch of agent pull requests together and shows which combine, which conflict, which break tests and which were not tried.",
        "pip install pr-merge-audit", ["agent pull requests", "JSON report"]),
    "release-drift": ("Compares each package a lockfile change upgrades, so an agent's dependency bump shows the new code that runs at install or startup.",
        "pip install release-drift", ["CI recipe", "JSON", "PyPI", "npm"]),
    "suite-gate": ("Runs git-surface, trust-path, release-drift and git-overlap on a branch and gives one verdict from versioned rules. Command, GitHub Action or MCP server.",
        "pip install suite-gate", ["GitHub Action", "MCP", "JSON"]),
    "devdrop": ("Installs one Android or iOS build on every attached phone, tablet, emulator and "
                "simulator, and skips any device the build cannot run on, with the reason.",
                "pip install git+https://github.com/jacob-adm/devdrop", ["JUnit", "JSON", "adb", "Xcode"]),
    "devdrop-agent-testers": ("devdrop and mobile-agent-testers run on the same Android apps, each alone "
                              "and then together, with every run published.",
                              "github.com/jacob-adm/devdrop-agent-testers", ["study", "Android", "AI tester"]),
    "air-sweep": ("Lists the aircraft near a point right now, nearest first, as a command, one "
                  "JSON object or an MCP tool an agent can call.",
                  "air-sweep --json --airborne LAT LON", ["MCP", "JSON", "ADS-B"]),
    "origin-count": ("Tells an agent how many separate sources are behind a set of news pages. "
                     "Republished copies of one report count once.",
                     "origin-count --json --bundle FILE", ["MCP", "JSON", "Offline"]),
    "local-take": ("Makes short video clips with sound from a prompt or a still image, using a "
                   "model that runs on your Mac.",
                   "local-take make --image FILE PROMPT", ["MCP", "JSON", "Local model"]),
    "tune-verdict": ("Fine-tunes small models on a Mac or Linux and says which run scores better "
                     "beyond the noise, and whether a GGUF's chat template changes the score.",
                     "tune-verdict verdict --base FILE RUN_FILE...", ["MCP", "JSON", "MLX", "PyTorch"]),
    "lakehouse-receipts": ("Says whether a failed Databricks run is safe to repair, finds runs that wrote "
                           "rows twice, runs tests there and deploys only what was approved.",
                           "lakehouse-receipts repair RUN_ID", ["Databricks", "Unity Catalog", "JSON"]),
    "ado-board-agent": ("Runs any coding agent from Azure DevOps Boards cards. One agent takes a card, and "
                        "the tool closes it only after the pull request is merged.",
                        "ado-board-agent watch --once", ["Azure DevOps", "GitHub", "JSON"]),
    "bug-age": ("Measures how long fixed bugs lived, in commits, days and releases, from git "
                "history alone. Rust and Python projects, with an MCP server that reads its reports.",
                "pip install bug-age", ["MCP", "JSON", "metrics"]),
    "concept-pair-grader": ("Notebook that measures whether independent judges agree with the 38 grades "
                            "of an interdisciplinary assessment. Only AI models have judged so far.",
                            "concept_pair_grader.ipynb", ["notebook", "AI judges", "Krippendorff's alpha"]),
    "ergonet": ("Recorded demo of Ergonet, a multi-agent development system. The three deliverables "
                "shown were prepared in advance. Not publicly available.",
                "jacob-adm.github.io/ergonet-artifacts", ["demo video", "walkthrough", "known issue"]),
    "ergonet-tracker": ("Project tracker that compiles Gherkin stories into the context an agent needs, "
                        "standalone or linked to Ergonet. Not publicly available.",
                        "ergonet-tracker-showcase.netlify.app", ["demo video", "diagrams", "Gherkin"]),
    "PromptPro": ("Desktop prompt manager for macOS and Linux, with clipboard capture and a browser "
                  "extension that shares the same local library.",
                  "github.com/jacob-adm/promptpro", ["macOS", "Linux", "browser extension"]),
    "raised-panes": ("Skin for iTerm2 on macOS that turns every pane into its own raised card. Light, "
                     "dark, or the two alternating like an Othello board.",
                     "panes othello", ["iTerm2", "macOS", "Python"]),
    "rhythm-wheel": ("Web app that shows a rhythm as a circle. Turn the rings until eleven dance "
                     "rhythms fall into place, hear them and see the steps.",
                     "jacob-adm.github.io/rhythm-wheel", ["web app", "offline", "music"]),
    "studies": ("Field study, attack replays, benchmarks and related tools, with the method and "
                "evidence behind each tool and what it missed.",
                "field-study.md and replays.md", ["method", "replays", "benchmarks"]),
}


def wrap(text, width):
    lines, line = [], ""
    for word in text.split():
        if len(line) + len(word) + 1 > width and line:
            lines.append(line)
            line = word
        else:
            line = f"{line} {word}".strip()
    return lines + [line]


def svg(w, h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}">{body}</svg>\n')


# Highlighted cards with their own note: note, the parts they join, the result, and the result as alt text.
FEATURED = {
    "suite-gate": ("The four tools become one check with one answer, and it keeps every finding that led to it. "
                   "The rules come from the base branch, so a branch cannot loosen them for itself.",
                   ["git-surface", "trust-path", "release-drift", "git-overlap"], "pass, warn, fail or error",
                   "The verdict is pass, warn, fail or error."),
    "PromptPro": ("One shortcut puts a saved prompt into the app or web page you are using. There is no account, and "
                  "the desktop app opens no network connection.",
                  ["desktop app", "browser extension", "command line", "MCP server"], "one local library",
                  "The desktop app, browser extension, command line and MCP server share one local library."),
}
HIGHLIGHTED = {"harness-2609", "harness2"}  # the normal card in the highlight colours


def featured_card(name, t, wide=False):
    """The highlighted card: description, note, the parts it joins with their result, install, chips."""
    desc, install, chips = TOOLS[name]
    note, steps, result, _ = FEATURED[name]
    w, width = (ROW_W, 112) if wide else (CARD_W, 54)
    b = [f'<text x="24" y="42" font-family="{MONO}" font-size="23" font-weight="700" fill="{t["accent"]}">{escape(name)}</text>']
    y = 70
    for text, color in ((desc, t["text"]), (note, t["muted"])):
        for line in wrap(text, width):
            b.append(f'<text x="24" y="{y}" font-family="{FONT}" font-size="13.5" fill="{color}">{escape(line)}</text>')
            y += 19
        y += 7
    x = 24
    y -= 9
    for step in steps:
        sw = round(7.3 * len(step)) + 18
        if x + sw > w - 22:
            x, y = 24, y + 32
        b.append(f'<rect x="{x}" y="{y}" width="{sw}" height="26" rx="6" fill="{t["bg"]}" stroke="{t["border"]}"/>')
        b.append(f'<text x="{x + sw/2}" y="{y+17}" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{t["text"]}">{step}</text>')
        x += sw + 7
    if not wide:
        x, y = 24, y + 32
    b.append(f'<text x="{x + (6 if wide else 0)}" y="{y+18}" font-family="{FONT}" font-size="14" font-weight="700" fill="{t["accent"]}">\u2192 {result}</text>')
    y += 38
    b.append(f'<rect x="24" y="{y}" width="{w-48}" height="24" rx="5" fill="{t["bg"]}"/>')
    b.append(f'<text x="34" y="{y+17}" font-family="{MONO}" font-size="12" fill="{t["text"]}">{escape(install)}</text>')
    y += 32
    x = 24
    for c in chips:
        cw = 7 * len(c) + 16
        b.append(f'<rect x="{x}" y="{y}" width="{cw}" height="20" rx="10" fill="{t["bg"]}"/>')
        b.append(f'<text x="{x + cw/2}" y="{y+14}" text-anchor="middle" font-family="{FONT}" font-size="11.5" font-weight="600" fill="{t["accent"]}">{escape(c)}</text>')
        x += cw + 6
    h = y + 34
    frame = f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="10" fill="{t["chip"]}" stroke="{t["accent"]}" stroke-width="2"/>'
    return svg(w, h + 8, frame + "".join(b))  # as much space below as between the other rows


def is_split(name):
    """Cards with an install command, and the one that shares a row with such a card."""
    return TOOLS[name][1].startswith(("pip install ", "brew install ")) or name == "devdrop-agent-testers"


def split_card(name, t, wide=False):
    """The two images of a card whose command is text: the description and the chips."""
    desc, _, chips = TOOLS[name]
    w, max_lines, width = (ROW_W - CELL_PAD, 2, 108) if wide else (CARD_W - CELL_PAD, 3, 54)
    lines = wrap(desc, width)
    if len(lines) > max_lines:
        raise ValueError(f"{name}: description does not fit on {max_lines} lines")
    featured = name in FEATURED
    left, y = (16, 34) if featured else (0, 22)
    b = [f'<text x="{left}" y="{y}" font-family="{MONO}" font-size="{23 if featured else 17}" font-weight="700" fill="{t["accent"] if featured else t["text"]}">{escape(name)}</text>']
    y += 26
    blocks = [(lines, t["text"] if featured else t["muted"])]
    if featured:
        blocks.append((wrap(FEATURED[name][0], width - 4), t["muted"]))
    for block, color in blocks:
        for line in block:
            b.append(f'<text x="{left}" y="{y}" font-family="{FONT}" font-size="13.5" fill="{color}">{escape(line)}</text>')
            y += 19
        y += 7
    if featured:
        x, y = left, y - 9
        for step in FEATURED[name][1]:
            sw = round(7.3 * len(step)) + 18
            if x + sw > w - 14:
                x, y = left, y + 32
            b.append(f'<rect x="{x}" y="{y}" width="{sw}" height="26" rx="6" fill="{t["bg"]}" stroke="{t["border"]}"/>')
            b.append(f'<text x="{x + sw/2}" y="{y+17}" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{t["text"]}">{step}</text>')
            x += sw + 7
        if not wide:
            x, y = left, y + 32
        b.append(f'<text x="{x + (6 if wide else 0)}" y="{y+18}" font-family="{FONT}" font-size="14" font-weight="700" fill="{t["accent"]}">\u2192 {FEATURED[name][2]}</text>')
        h = y + 42
        b.insert(0, f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="8" fill="{t["chip"]}" stroke="{t["accent"]}" stroke-width="2"/>')
        head = svg(w, h + 8, "".join(b))
    else:
        head = svg(w, 42 + 19 * (len(lines) if wide else max_lines), "".join(b))  # cards that share a row are equally tall
    x, b = 0, []
    for c in chips:
        cw = 7 * len(c) + 16
        b.append(f'<rect x="{x}" y="6" width="{cw}" height="20" rx="10" fill="{t["chip"]}"/>')
        b.append(f'<text x="{x + cw/2}" y="20" text-anchor="middle" font-family="{FONT}" font-size="11.5" font-weight="600" fill="{t["accent"]}">{escape(c)}</text>')
        x += cw + 6
    return head, svg(w, 28, "".join(b))


def card(name, t, wide=False):
    if name in FEATURED:
        return featured_card(name, t, wide)
    desc, install, chips = TOOLS[name]
    w, max_lines = (ROW_W, 2) if wide else (CARD_W, 3)
    lines = wrap(desc, 112 if wide else 54)
    if len(lines) > max_lines:
        raise ValueError(f"{name}: description does not fit on {max_lines} lines")
    h = 115 + 19 * (len(lines) if wide else max_lines)  # cards that share a row are equally tall
    size = min(12, round(356 / (0.61 * len(install)), 1))  # a long command shrinks to fit its box
    title, inner, chip = t["text"], t["code"], t["chip"]
    frame = (f'<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="10" fill="{t["bg"]}" stroke="{t["border"]}"/>'
             f'<rect x="0.5" y="0.5" width="5" height="{h-1}" rx="2" fill="{t["accent"]}"/>')
    if name in HIGHLIGHTED:
        title, inner, chip = t["accent"], t["bg"], t["bg"]
        frame = f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="10" fill="{t["chip"]}" stroke="{t["accent"]}" stroke-width="2"/>'
    b = [frame,
         f'<text x="22" y="34" font-family="{MONO}" font-size="17" font-weight="700" fill="{title}">{escape(name)}</text>']
    for i, line in enumerate(lines):
        b.append(f'<text x="22" y="{60 + i*19}" font-family="{FONT}" font-size="13.5" fill="{t["muted"]}">{escape(line)}</text>')
    b.append(f'<rect x="22" y="{h-62}" width="{w-44}" height="24" rx="5" fill="{inner}"/>')
    b.append(f'<text x="32" y="{h-45}" font-family="{MONO}" font-size="{size}" fill="{t["text"]}">{escape(install)}</text>')
    x = 22
    for c in chips:
        cw = 7 * len(c) + 16
        b.append(f'<rect x="{x}" y="{h-30}" width="{cw}" height="20" rx="10" fill="{chip}"/>')
        b.append(f'<text x="{x + cw/2}" y="{h-16}" text-anchor="middle" font-family="{FONT}" font-size="11.5" font-weight="600" fill="{t["accent"]}">{escape(c)}</text>')
        x += cw + 6
    return svg(w, h + 2, "".join(b))  # 2px of space, so rows are as far apart as columns


def divider(number, t):
    b = f'<rect x="0" y="48" width="48" height="4" rx="2" fill="{t["accent"]}"/>'
    if number:
        b += (f'<text x="0" y="98" font-family="{MONO}" font-size="44" font-weight="700" '
              f'fill="{t["border"]}">{number}</text>')
    return svg(DIVIDER_W, 100 if number else 52, b)


STAGES = [
    ("Agent starts", ["glassbox reach"]),
    ("Agent branches", ["git surface", "git overlap"]),
    ("Pull request and CI", ["trust-path", "release-drift", "pr-merge-audit", "suite-gate"]),
    ("Release", ["release-drift", "devdrop"]),
    ("Afterwards", ["glassbox persist", "bug-age"]),
]


REPO = "https://github.com/jacob-adm/"
CELL_W, CELL_H, RAIL_H = 172, 32, 66
ROW_W, CARD_W = 844, 418  # the 846px README column, less room for an 8px gutter that varies with font size
WIDE = {"bug-age", "concept-pair-grader", "glassbox", "pr-merge-audit", "PromptPro", "studies", "suite-gate"}
CELL_PAD = 28  # the space and border GitHub puts around the content of a table cell
WIDE_FROM = 1280  # window width at which the README column reaches ROW_W
DIVIDER_W = 240
DIVIDERS = ["01", "02", "03", "04", "05", "06", ""]
BEGIN, END = "<!-- flow:begin -->", "<!-- flow:end -->"


def slug(tool):
    return tool.replace(" ", "-")


def repo(tool):
    """glassbox reach and glassbox persist are commands of one tool; the rest are repositories."""
    return REPO + ("glassbox" if tool.startswith("glassbox ") else slug(tool))


def rail(t):
    w = CELL_W * len(STAGES)
    b = [f'<line x1="{CELL_W/2}" y1="44" x2="{w-CELL_W/2}" y2="44" stroke="{t["border"]}" stroke-width="2"/>']
    for i, (stage, _) in enumerate(STAGES):
        cx = CELL_W * i + CELL_W / 2
        b.append(f'<text x="{cx}" y="18" text-anchor="middle" font-family="{FONT}" font-size="13" font-weight="700" fill="{t["text"]}">{escape(stage)}</text>')
        b.append(f'<circle cx="{cx}" cy="44" r="7" fill="{t["bg"]}" stroke="{t["accent"]}" stroke-width="3"/>')
    return svg(w, RAIL_H, "".join(b))


def chip(tool, t):
    bw, cx = 8 * len(tool) + 20, CELL_W / 2
    return svg(CELL_W, CELL_H,
               f'<rect x="{cx - bw/2}" y="4" width="{bw}" height="24" rx="6" fill="{t["chip"]}"/>'
               f'<text x="{cx}" y="20" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{t["accent"]}">{escape(tool)}</text>')


def picture(name, alt, width):
    return (f'<picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/{name}.svg">'
            f'<img src="assets/flow/{name}.svg" alt="{escape(alt)}" width="{width}"></picture>')


def flow_html():
    """README block: the rail, then one row of linked chips per depth."""
    stages = "; ".join(f"{s} ({', '.join(tools)})" for s, tools in STAGES)
    rows = [picture("rail", f"Where each tool runs: {stages}", "100%")]
    for j in range(max(len(tools) for _, tools in STAGES)):
        cells = []
        for _, tools in STAGES:
            if j < len(tools):
                tool = tools[j]
                cells.append(f'<a href="{repo(tool)}">{picture(slug(tool), tool, "20%")}</a>')
            else:
                cells.append(picture("blank", "", "20%"))
        rows.append("".join(cells))
    return "<p>\n" + "<br>\n".join(rows) + "\n</p>"


def card_picture(name, file, alt, width):
    dark, size, wide = "(prefers-color-scheme: dark)", f' width="{width}"', ""
    if name in WIDE:
        # No width attribute: each file is shown at its own size.
        big, size = f"(min-width: {WIDE_FROM}px)", ""
        wide = (f'<source media="{dark} and {big}" srcset="assets/dark/wide/{file}">'
                f'<source media="{big} and (prefers-color-scheme: light)" srcset="assets/wide/{file}">')
    return (f'<picture>{wide}<source media="{dark}" srcset="assets/dark/{file}">'
            f'<img src="assets/{file}" alt="{alt}"{size}></picture>')


def card_html(name):
    text = f"{name}. {TOOLS[name][0]}"
    if name in FEATURED:
        text += f" {FEATURED[name][0]} {FEATURED[name][3]}"
    return card_picture(name, f"{name.lower()}.svg", escape(text, {'"': "&quot;"}),
                        CARD_W - CELL_PAD if is_split(name) else CARD_W)


def command_html(name):
    """The command as text and the chips, which follow the description in a split card."""
    chips = card_picture(name, f"{name.lower()}-chips.svg", "", CARD_W - CELL_PAD)
    return f"<br><code>{escape(TOOLS[name][1])}</code><br>{chips}</td>"


def write_readme():
    readme = OUT.parent / "README.md"
    s = readme.read_text()
    a, b = s.index(BEGIN) + len(BEGIN), s.index(END)
    s = s[:a] + "\n" + flow_html() + "\n" + s[b:]
    for name in TOOLS:
        s, n = re.subn(rf'<picture>(?:(?!</picture>).)*<img src="assets/{name.lower()}\.svg"[^>]*></picture>',
                       lambda _: card_html(name), s)
        if n != 1:
            raise ValueError(f"{name}: {n} cards in README.md")
        if is_split(name):
            s, n = re.subn(rf'(<img src="assets/{name.lower()}\.svg"[^>]*></picture></a>)<br><code>.*?</td>',
                           lambda m: m[1] + command_html(name), s)
            if n != 1:
                raise ValueError(f"{name}: {n} commands in README.md")
    readme.write_text(s)


def write_card(folder, name, t, wide=False):
    if is_split(name):
        head, chips = split_card(name, t, wide)
        (folder / f"{name.lower()}.svg").write_text(head)
        (folder / f"{name.lower()}-chips.svg").write_text(chips)
    else:
        (folder / f"{name.lower()}.svg").write_text(card(name, t, wide))


def main():
    for theme, t in THEMES.items():
        d = OUT if theme == "light" else OUT / "dark"
        d.mkdir(exist_ok=True)
        for name in TOOLS:
            write_card(d, name, t)
        for sub in ("wide", "section"):
            (d / sub).mkdir(exist_ok=True)
        for name in WIDE:
            write_card(d / "wide", name, t, wide=True)
        for number in DIVIDERS:
            (d / "section" / f"{number or 'plain'}.svg").write_text(divider(number, t))
        f = d / "flow"
        f.mkdir(exist_ok=True)
        (f / "rail.svg").write_text(rail(t))
        (f / "blank.svg").write_text(svg(CELL_W, CELL_H, ""))
        for tool in {tool for _, tools in STAGES for tool in tools}:
            (f / f"{slug(tool)}.svg").write_text(chip(tool, t))
    write_readme()


if __name__ == "__main__":
    main()
