"""Generate the profile README's SVG cards, group headers and flow diagram.

The flow diagram is split into a rail and one image per tool so each tool links to
its repository; GitHub shows SVGs as images, so links inside one SVG do nothing.

Run from the repository root with python3 assets/build.py.
Writes assets/<name>.svg (light) and assets/dark/<name>.svg (dark), and the
flow block of README.md between its flow:begin and flow:end markers.
"""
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
                "with six diagrams and a recorded walkthrough of its HUD.",
                "homenet-master-blueprint.netlify.app", ["architecture", "diagrams", "video"]),
    "glassbox": ("Reports what an agent started from your terminal can read, what it leaves "
                 "behind, and what it does while it runs. macOS and Linux.",
                 "brew install jacob-adm/tap/glassbox", ["gate", "JSON", "Rust"]),
    "workstation": ("Hardened, reproducible environment for running coding agents, with supply-chain "
                    "quarantine, credential isolation, worktree isolation, task-queue supervision.",
                    "./tests/sandbox.sh", ["Ubuntu", "macOS", "shell"]),
    "harness-2609": ("Small coding agent harness that implements the 18 recommendations of "
                     "arXiv 2609.00006, each traced to a test. Independent and unofficial.",
                     'h2609 --check "make test" "Fix the failing test"', ["sandbox", "MCP", "ACP"]),
    "harness2": ("Google Research framework that refines an agent's harness for each task. My merge "
                 "removes listed API keys and host tokens from agent subprocesses.",
                 "google-research/harness2 pull request 37", ["contributor", "merged", "Python"]),
    "git-surface": ("Flags agent branches that change what runs or is trusted, such as CLAUDE.md, AGENTS.md, .mcp.json, hooks, workflows and lockfiles.",
        "pip install git-surface", ["CI recipe", "agent configs", "JSON"]),
    "git-overlap": ("Shows which parallel agent branches will conflict before any merge, including uncommitted work in agent worktrees.",
        "pip install git-overlap", ["parallel agents", "worktrees", "JSON"]),
    "trust-path": ("Finds where issue or pull request text can reach an AI agent action holding a secret, or a publishing token, in GitHub Actions.",
        "pip install trust-path", ["CI recipe", "agent actions", "JSON"]),
    "pr-merge-audit": ("Merge-tests every open pull request together, so a batch of agent pull requests shows which combine, which conflict and which break tests.",
        "pip install pr-merge-audit", ["agent pull requests", "JSON report"]),
    "release-drift": ("Compares each package a lockfile change upgrades, so an agent's dependency bump shows the new code that runs at install or startup.",
        "pip install release-drift", ["CI recipe", "JSON", "PyPI", "npm"]),
    "suite-gate": ("Runs the branch and pull request checks above together and gives one verdict from versioned rules, as a command, a GitHub Action or an MCP server for agents.",
        "pip install suite-gate", ["GitHub Action", "MCP", "JSON"]),
    "devdrop": ("Installs one Android or iOS build on every attached phone, tablet, emulator and "
                "simulator, and skips any device the build cannot run on, with the reason.",
                "pip install git+https://github.com/jacob-adm/devdrop", ["JUnit", "JSON", "adb", "Xcode"]),
    "air-sweep": ("Lists the aircraft near a point right now, nearest first, as a command, one "
                  "JSON object or an MCP tool an agent can call.",
                  "air-sweep --json --airborne LAT LON", ["MCP", "JSON", "ADS-B"]),
    "origin-count": ("Tells an agent how many separate sources are behind a set of news pages. "
                     "Republished copies of one report count once.",
                     "origin-count --json --bundle FILE", ["MCP", "JSON", "Offline"]),
    "bug-age": ("Measures how long fixed bugs lived, in commits, days and releases, from git "
                "history alone. Rust and Python projects.",
                "pip install bug-age", ["JSON", "metrics"]),
    "concept-pair-grader": ("Notebook that measures whether independent human and AI judges agree with "
                            "the 38 grades in an interdisciplinary concept assessment.",
                            "concept_pair_grader.ipynb", ["notebook", "AI judges", "Krippendorff's alpha"]),
    "ergonet": ("Uncut demo of Ergonet, a multi-agent development system with sandboxed "
                "containers, spend limits and human review gates. Not publicly available.",
                "jacob-adm.github.io/ergonet-artifacts", ["demo video", "walkthrough", "known issue"]),
    "ergonet-tracker": ("Project tracker that compiles Gherkin stories into the context an agent needs, "
                        "standalone or linked to Ergonet. Not publicly available.",
                        "ergonet-tracker-showcase.netlify.app", ["demo video", "diagrams", "Gherkin"]),
    "promptpro": ("Desktop prompt manager for macOS and Linux, with clipboard capture and a browser "
                  "extension that shares the same local library.",
                  "github.com/jacob-adm/promptpro", ["macOS", "Linux", "browser extension"]),
    "studies": ("Field study, attack replays, benchmarks and related tools, with the method and "
                "evidence behind each tool and what it missed.",
                "field-study.md and replays.md", ["method", "replays", "benchmarks"]),
}

GROUPS = {
    "g1": ("01", "Agent harness", "Contain and audit the agent itself, before, during and after a session."),
    "g2": ("02", "Agentic DevOps", "Gates for repositories where coding agents write the branches, pull requests and dependency changes."),
    "g3": ("03", "Agent tools", "Commands and MCP tools an agent calls during a task."),
    "g4": ("04", "Mobile", "Builds onto every device on the desk at once."),
    "g5": ("05", "Apps", "Desktop apps for everyday work."),
    "g6": ("06", "Research", "Measurement, experiments and the studies behind the tools."),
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


def card(name, t):
    desc, install, chips = TOOLS[name]
    w, h = 420, 172
    b = [f'<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="10" fill="{t["bg"]}" stroke="{t["border"]}"/>',
         f'<rect x="0.5" y="0.5" width="5" height="{h-1}" rx="2" fill="{t["accent"]}"/>',
         f'<text x="22" y="34" font-family="{MONO}" font-size="17" font-weight="700" fill="{t["text"]}">{escape(name)}</text>']
    for i, line in enumerate(wrap(desc, 54)[:3]):
        b.append(f'<text x="22" y="{60 + i*19}" font-family="{FONT}" font-size="13.5" fill="{t["muted"]}">{escape(line)}</text>')
    b.append(f'<rect x="22" y="{h-62}" width="{w-44}" height="24" rx="5" fill="{t["code"]}"/>')
    b.append(f'<text x="32" y="{h-45}" font-family="{MONO}" font-size="12" fill="{t["text"]}">{escape(install)}</text>')
    x = 22
    for c in chips:
        cw = 7 * len(c) + 16
        b.append(f'<rect x="{x}" y="{h-30}" width="{cw}" height="20" rx="10" fill="{t["chip"]}"/>')
        b.append(f'<text x="{x + cw/2}" y="{h-16}" text-anchor="middle" font-family="{FONT}" font-size="11.5" font-weight="600" fill="{t["accent"]}">{escape(c)}</text>')
        x += cw + 6
    return svg(w, h, "".join(b))


def header(key, t):
    num, title, sub = GROUPS[key]
    w, h = 860, 64
    b = [f'<text x="0" y="30" font-family="{MONO}" font-size="15" font-weight="700" fill="{t["accent"]}">{num}</text>',
         f'<text x="34" y="30" font-family="{FONT}" font-size="22" font-weight="700" fill="{t["text"]}">{escape(title)}</text>',
         f'<text x="34" y="52" font-family="{FONT}" font-size="14" fill="{t["muted"]}">{escape(sub)}</text>',
         f'<line x1="0" y1="62.5" x2="{w}" y2="62.5" stroke="{t["border"]}"/>']
    return svg(w, h, "".join(b))


STAGES = [
    ("Agent starts", ["glassbox reach"]),
    ("Agent branches", ["git surface", "git overlap"]),
    ("Pull request and CI", ["trust-path", "release-drift", "pr-merge-audit", "suite-gate"]),
    ("Release", ["release-drift", "devdrop"]),
    ("Afterwards", ["glassbox persist", "bug-age"]),
]


REPO = "https://github.com/jacob-adm/"
CELL_W, CELL_H, RAIL_H = 172, 32, 66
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


def write_readme():
    readme = OUT.parent / "README.md"
    s = readme.read_text()
    a, b = s.index(BEGIN) + len(BEGIN), s.index(END)
    readme.write_text(s[:a] + "\n" + flow_html() + "\n" + s[b:])


def main():
    for theme, t in THEMES.items():
        d = OUT if theme == "light" else OUT / "dark"
        d.mkdir(exist_ok=True)
        for name in TOOLS:
            (d / f"{name}.svg").write_text(card(name, t))
        for key in GROUPS:
            (d / f"{key}.svg").write_text(header(key, t))
        f = d / "flow"
        f.mkdir(exist_ok=True)
        (f / "rail.svg").write_text(rail(t))
        (f / "blank.svg").write_text(svg(CELL_W, CELL_H, ""))
        for tool in {tool for _, tools in STAGES for tool in tools}:
            (f / f"{slug(tool)}.svg").write_text(chip(tool, t))
    write_readme()


if __name__ == "__main__":
    main()
