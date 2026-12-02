"""Generate the SVG banners used across the GitHub profile and its repositories.

One visual system, one source of truth:

    python scripts/banners.py                 # profile + featured banners -> assets/
    python scripts/banners.py --repos ../     # also write <repo>/.github/banner.svg
                                              # for every repo checked out under ../

Pure standard library. Output is static SVG (no external fonts or scripts), so it
renders identically through GitHub's image proxy and loads fast on mobile.
"""

from __future__ import annotations

import argparse
from html import escape
from pathlib import Path

# ── palette ──────────────────────────────────────────────────────────────────
BG = "#080B10"
PANEL = "#0D1219"
GREEN = "#00FF9C"
CYAN = "#00D9FF"
PURPLE = "#9D7CFF"
TEXT = "#E6EDF3"
MUTED = "#8B949E"
DIM = "#3A4350"
MONO = "'JetBrains Mono','SFMono-Regular',Menlo,Consolas,'Liberation Mono',monospace"

DOMAINS = {
    "01": ("SECURITY ENGINEERING", GREEN),
    "02": ("AI &amp; INTELLIGENT SYSTEMS", CYAN),
    "03": ("SOFTWARE &amp; RESEARCH", PURPLE),
}

# ── repository metadata (every line here is grounded in the repo's code) ─────
REPOS = {
    "ai-threat-detection": (
        "01", "AI Web Threat Detection",
        "Signature + behavioural detection over nginx access logs",
        "Python 3.12 · Redis · pytest · ML ensemble (in progress)",
    ),
    "WinHardener": (
        "01", "WinHardener",
        "CIS Windows 11 auditing &amp; remediation for air-gapped OT endpoints",
        "Python · Flask · secedit · reg.exe · sc.exe · fpdf2",
    ),
    "cybersecurity-home-lab": (
        "01", "SafeLine WAF Home Lab",
        "Attacker / defender web-security lab on VMware Fusion",
        "Kali Linux · Ubuntu Server · DVWA · SafeLine WAF",
    ),
    "linux-system-monitor": (
        "01", "Linux System Monitor",
        "CPU, memory and disk snapshots written to timestamped reports",
        "Python · psutil",
    ),
    "robot_system_basics": (
        "01", "Robot System Basics",
        "Encrypted robot command channel over TCP + binary packet decoding",
        "Python · socket · cryptography (Fernet) · struct",
    ),
    "rl-derivative-hedging": (
        "02", "QuantLab: RL Derivative Hedging",
        "Reproducible engine benchmarking PPO against delta hedging",
        "Python 3.11 · Gymnasium · Stable-Baselines3 · PyTorch · SciPy",
    ),
    "cnn_digit_recognition": (
        "02", "CNN Digit Recognition",
        "Keras CNN on MNIST with a draw-and-predict desktop app",
        "Python · TensorFlow / Keras · Tkinter · Pillow",
    ),
    "local-llm-lab": (
        "02", "Local LLM Lab",
        "Running and measuring Qwen3 8B locally through Ollama",
        "Python · Ollama · Qwen3 8B (Q4_K_M) · Apple Silicon",
    ),
    "opencv-image-features": (
        "02", "OpenCV Image Features",
        "Grayscale → Gaussian blur → Canny edges → contours",
        "Python · OpenCV · NumPy · Matplotlib",
    ),
    "Order-flow-imbalances": (
        "03", "Order Flow Imbalance",
        "OFI features and baseline models on simulated order-book data",
        "Python · pandas · scikit-learn · Jupyter",
    ),
    "tib-ros2": (
        "03", "Team Tiburon: ROS 2 Induction",
        "Control, timing, sensor sync and encrypted telemetry in ROS 2",
        "ROS 2 Jazzy · Python · message_filters · Tkinter",
    ),
    "Flowmint": (
        "03", "FlowMint",
        "Revenue-share NFTs with an off-chain API and dashboard",
        "Solidity · Hardhat · FastAPI · SQLAlchemy · Next.js · wagmi",
    ),
    "neetcode-submissions": (
        "03", "NeetCode Submissions",
        "Data structures &amp; algorithms practice, solved in C++",
        "C++ · arrays · two pointers · sliding window · stacks · lists",
    ),
}


# Projects shown with a full banner in the profile README's "Featured work".
FEATURED = ["ai-threat-detection", "WinHardener", "rl-derivative-hedging"]


def grid(w: int, h: int, step: int = 32) -> str:
    lines = [f'<path d="M{x} 0V{h}" />' for x in range(step, w, step)]
    lines += [f'<path d="M0 {y}H{w}" />' for y in range(step, h, step)]
    return (
        f'<g stroke="{GREEN}" stroke-opacity="0.045" stroke-width="1">'
        + "".join(lines)
        + "</g>"
    )


def corners(w: int, h: int, color: str, inset: int = 14, size: int = 18) -> str:
    i, s = inset, size
    d = (
        f"M{i} {i + s}V{i}H{i + s} M{w - i - s} {i}H{w - i}V{i + s} "
        f"M{w - i} {h - i - s}V{h - i}H{w - i - s} M{i + s} {h - i}H{i}V{h - i - s}"
    )
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="2" stroke-opacity="0.8"/>'


def network(cx: int, cy: int, scale: float, color: str, accent: str) -> str:
    """Small layered graph: reads as a neural net and as a network topology."""
    layers = [(-1.0, [-0.6, 0.0, 0.6]), (0.0, [-0.9, -0.3, 0.3, 0.9]), (1.0, [-0.45, 0.45])]
    pts = [[(cx + lx * 110 * scale, cy + y * 100 * scale) for y in ys] for lx, ys in layers]
    edges = []
    for a, b in zip(pts, pts[1:]):
        for (x1, y1) in a:
            for (x2, y2) in b:
                edges.append(f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}"/>')
    nodes = []
    for li, layer in enumerate(pts):
        for ni, (x, y) in enumerate(layer):
            hot = li == 2 and ni == 0
            fill = accent if hot else BG
            nodes.append(
                f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{7 * scale:.1f}" fill="{fill}" '
                f'stroke="{accent if hot else color}" stroke-width="2"/>'
            )
    return (
        f'<g stroke="{color}" stroke-opacity="0.28" stroke-width="1.2">{"".join(edges)}</g>'
        + "".join(nodes)
    )


def svg(w: int, h: int, body: str, title: str) -> str:
    title = escape(title, quote=True)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" aria-label="{title}">'
        f"<title>{title}</title>"
        f'<rect width="{w}" height="{h}" rx="12" fill="{BG}"/>'
        f"{body}</svg>\n"
    )


def fit(text: str, max_px: float, preferred: int) -> int:
    """Largest font size (<= preferred) that keeps monospace text within max_px."""
    plain = text.replace("&amp;", "&")
    return int(min(preferred, max_px / (0.62 * max(len(plain), 1))))


def profile_banner() -> str:
    w, h = 1280, 340
    tags = []
    x = 64
    for code, (label, color) in DOMAINS.items():
        text = f"{code} — {label}"
        width = int(0.62 * 15 * len(text.replace("&amp;", "&"))) + 36
        tags.append(
            f'<rect x="{x}" y="262" width="{width}" height="38" rx="6" fill="{PANEL}" '
            f'stroke="{color}" stroke-opacity="0.55"/>'
            f'<text x="{x + 18}" y="286" fill="{color}" font-size="15" '
            f'font-weight="600">{text}</text>'
        )
        x += width + 14
    body = (
        grid(w, h)
        + corners(w, h, GREEN)
        + f'<g font-family="{MONO}">'
        + f'<text x="64" y="70" font-size="17" fill="{MUTED}">'
        f'<tspan fill="{GREEN}">niranjan@nitr</tspan>:<tspan fill="{CYAN}">~</tspan>$ whoami'
        f'<tspan fill="{GREEN}" font-weight="700"> ▌</tspan></text>'
        + f'<text x="62" y="148" font-size="68" font-weight="800" fill="{TEXT}" '
        f'letter-spacing="2">NIRANJAN K</text>'
        + f'<text x="64" y="192" font-size="21" fill="{CYAN}">'
        "Cyber developer · security tooling · ML systems · numerical research</text>"
        + f'<text x="64" y="226" font-size="16" fill="{MUTED}">'
        "B.Tech Computer Science &amp; Engineering · NIT Rourkela</text>"
        + "".join(tags)
        + "</g>"
        + network(1060, 150, 1.0, CYAN, GREEN)
    )
    return svg(w, h, body, "Niranjan K: cyber developer")


def repo_banner(name: str) -> str:
    code, title, tagline, stack = REPOS[name]
    label, color = DOMAINS[code]
    w, h = 1280, 260
    tsize = fit(title, 860, 50)
    body = (
        grid(w, h)
        + corners(w, h, color)
        + f'<rect x="0" y="0" width="6" height="{h}" fill="{color}"/>'
        + f'<g font-family="{MONO}">'
        + f'<text x="56" y="58" font-size="15" fill="{MUTED}">'
        f'<tspan fill="{color}" font-weight="700">{code} // {label}</tspan>'
        f'<tspan fill="{DIM}">  ·  </tspan>github.com/Niranjan20061907/{escape(name)}</text>'
        + f'<text x="54" y="{96 + tsize}" font-size="{tsize}" font-weight="800" '
        f'fill="{TEXT}">{title}</text>'
        + f'<text x="56" y="{140 + tsize}" font-size="{fit(tagline, 900, 20)}" '
        f'fill="{color}">{tagline}</text>'
        + f'<text x="56" y="{h - 34}" font-size="{fit(stack, 900, 15)}" fill="{MUTED}">'
        f'<tspan fill="{color}">›</tspan> {stack}</text>'
        + "</g>"
        + network(1110, 130, 0.78, color, color)
    )
    return svg(w, h, body, f"{title.replace('&amp;', '&')}: {tagline.replace('&amp;', '&')}")


def main() -> None:
    root = Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser()
    parser.add_argument("--repos", type=Path, help="folder containing repo checkouts")
    args = parser.parse_args()

    (root / "assets").mkdir(exist_ok=True)
    (root / "assets" / "banner.svg").write_text(profile_banner(), encoding="utf-8")
    print("wrote assets/banner.svg")

    featured = root / "assets" / "featured"
    featured.mkdir(exist_ok=True)
    for name in FEATURED:
        (featured / f"{name}.svg").write_text(repo_banner(name), encoding="utf-8")
        print(f"wrote assets/featured/{name}.svg")

    if args.repos:
        for name in REPOS:
            repo = args.repos / name
            if not repo.is_dir():
                print(f"skip {name} (not checked out)")
                continue
            out = repo / ".github" / "banner.svg"
            out.parent.mkdir(exist_ok=True)
            out.write_text(repo_banner(name), encoding="utf-8")
            print(f"wrote {out}")


if __name__ == "__main__":
    main()
