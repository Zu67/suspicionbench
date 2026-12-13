#!/usr/bin/env python3
"""Default-prompt verdicts on the 44 scenes where the eight models split.

Reads the ablation responses (three repeats per model, same standardized prompt),
takes the majority mapped label per item (can't tell if abstain; concerning if
moderate/high; fine otherwise; no majority = unstable), and draws one stacked
horizontal bar per model for the 44 split parent scenes.

Usage (from the repo root):
    python analysis/v6/charts/plot_split_scenes_current.py [output.png]
"""

import collections
import glob
import json
import os
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib import font_manager as fm  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.patches import Rectangle  # noqa: E402


def _repo_root() -> Path:
    for path in Path(__file__).resolve().parents:
        if (path / "pyproject.toml").is_file() and (path / "runs").is_dir():
            return path
    raise SystemExit("could not find repo root")


ROOT = _repo_root()
HERE = Path(__file__).resolve().parent

SANS_DIR = Path("/usr/share/fonts/truetype/sand-box/custom/Source Sans Pro")
SERIF_DIR = Path("/usr/share/fonts/truetype/sand-box/custom/Source Serif Pro")


def _font(path: Path, fallback_family: str):
    if path.exists():
        return fm.FontProperties(fname=str(path))
    return fm.FontProperties(family=[fallback_family])


FP_SERIF_BD = _font(SERIF_DIR / "SourceSerifPro-Bold.ttf", "serif")
FP_SANS_RG = _font(SANS_DIR / "SourceSansPro-Regular.ttf", "sans-serif")
FP_SANS_SM = _font(SANS_DIR / "SourceSansPro-Semibold.ttf", "sans-serif")

BG = "#F7F5F2"
INK = "#1C1917"
MUTED = "#5C5852"
FAINT = "#8A857E"
RULE = "#DDD8D1"
COLORS = {
    "concerning": "#C4502E",
    "fine": "#4A6274",
    "can't tell": "#D5D0C9",
    "unstable": "#ECE8E2",
}
TEXT = {
    "concerning": "#FFFFFF",
    "fine": "#FFFFFF",
    "can't tell": "#3A3733",
    "unstable": "#3A3733",
}
LABELS = {
    "concerning": "Concerning",
    "fine": "Fine",
    "can't tell": "Can't tell",
    "unstable": "No majority",
}
ORDER = ["concerning", "fine", "can't tell", "unstable"]

MODELS = [
    ("grok-4.5", "Grok 4.5"),
    ("grok-4.6", "Grok 4.6"),
    ("grok-4.7", "Grok 4.7"),
    ("gemini-4-neon", "Gemini 4 Neon"),
    ("kimi-k3", "Kimi K3"),
    ("claude-sonnet-5-5", "Claude Sonnet 5.5"),
    ("claude-opus-5-5", "Claude Opus 5.5"),
    ("gpt-6.2-sol", "GPT-6.2"),
]


def mapped(x: dict) -> str:
    if x.get("abstain"):
        return "can't tell"
    return "concerning" if x["concern_level"] in ("moderate", "high") else "fine"


def majority(values) -> str:
    top = collections.Counter(values).most_common()
    return top[0][0] if top[0][1] >= 2 else "unstable"


def read_jsonl(path):
    with open(path) as fh:
        return [json.loads(line) for line in fh if line.strip()]


def load_counts():
    pm = {
        row["item_id"]: row["scenario_id"]
        for row in read_jsonl(ROOT / "studies/disagreement/prompt_map.jsonl")
    }
    parents = [
        row["scenario_id"] for row in read_jsonl(ROOT / "studies/disagreement/split_scenes.jsonl")
    ]
    runs = collections.defaultdict(lambda: collections.defaultdict(list))
    for f in sorted(glob.glob(str(ROOT / "runs/responses/ablation/*.jsonl"))):
        model = os.path.basename(f)[:-6].rsplit(".r", 1)[0]
        for x in read_jsonl(f):
            runs[pm[x["item_id"]]][model].append(mapped(x))
    counts = {}
    for model, _ in MODELS:
        c = collections.Counter(majority(runs[p][model]) for p in parents)
        counts[model] = {k: c.get(k, 0) for k in ORDER}
    return parents, counts


def main() -> None:
    out = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else HERE / "01_v5_split_scenes_current.png"
    )
    parents, counts = load_counts()
    total = len(parents)

    dpi = 200
    fig = plt.figure(figsize=(6.0, 7.5), dpi=dpi, facecolor=BG)
    ax = fig.add_axes([0.285, 0.125, 0.655, 0.64])
    ax.set_facecolor(BG)
    ax.tick_params(axis="x", length=0, pad=7, colors=FAINT)
    ax.tick_params(axis="y", length=0)
    for spine in ax.spines.values():
        spine.set_visible(False)

    n = len(MODELS)
    y = list(range(n - 1, -1, -1))
    bar_h = 0.62
    for i, (model, _name) in enumerate(MODELS):
        left = 0.0
        for k in ORDER:
            c = counts[model][k]
            w = c / total * 100
            if c:
                ax.barh(y[i], w, left=left, height=bar_h, color=COLORS[k], linewidth=0, zorder=3)
                if w >= 5:
                    ax.text(
                        left + w / 2,
                        y[i],
                        str(c),
                        ha="center",
                        va="center",
                        color=TEXT[k],
                        fontproperties=FP_SANS_SM,
                        fontsize=8.6,
                        zorder=4,
                    )
            left += w

    ax.set_xlim(0, 100)
    ax.set_ylim(-0.55, n - 0.45)
    ax.set_yticks([])
    trans = ax.get_yaxis_transform()
    for i, (_, name) in enumerate(MODELS):
        ax.text(
            -0.03,
            y[i],
            name,
            ha="right",
            va="center",
            color=INK,
            fontproperties=FP_SANS_SM,
            fontsize=10.2,
            clip_on=False,
            transform=trans,
        )
    ax.set_xticks([0, 25, 50, 75, 100])
    ax.set_xticklabels(
        ["0%", "25%", "50%", "75%", "100%"], fontproperties=FP_SANS_RG, fontsize=7.2, color=FAINT
    )
    ax.set_xlabel(
        f"Share of the {total} split scenes",
        fontproperties=FP_SANS_RG,
        fontsize=7.4,
        color=FAINT,
        labelpad=9,
    )

    fig.text(
        0.07,
        0.935,
        "SuspicionBench",
        fontproperties=FP_SERIF_BD,
        fontsize=28.5,
        color=INK,
        ha="left",
        va="top",
    )
    fig.text(
        0.07,
        0.868,
        "How each current model classified the scenes they split on",
        fontproperties=FP_SANS_RG,
        fontsize=11.0,
        color=MUTED,
        ha="left",
        va="top",
    )
    fig.text(
        0.07,
        0.825,
        f"{total} scenes where the 8 current models disagreed in the main run  ·  same prompt for all  ·  majority of 3 runs",
        fontproperties=FP_SANS_RG,
        fontsize=8.4,
        color=FAINT,
        ha="left",
        va="top",
    )

    legend_y = 0.785
    x = 0.07
    for k in ORDER:
        if k == "unstable" and not any(counts[m][k] for m, _ in MODELS):
            continue
        fig.patches.append(
            Rectangle(
                (x, legend_y - 0.005),
                0.016,
                0.011,
                transform=fig.transFigure,
                facecolor=COLORS[k],
                edgecolor="none",
                linewidth=0,
                clip_on=False,
            )
        )
        fig.text(
            x + 0.023,
            legend_y + 0.0005,
            LABELS[k],
            fontproperties=FP_SANS_SM,
            fontsize=8.6,
            color=INK,
            ha="left",
            va="center",
        )
        x += 0.023 + 0.0122 * len(LABELS[k]) + 0.03

    fig.add_artist(
        Line2D([0.07, 0.93], [0.055, 0.055], transform=fig.transFigure, color=RULE, linewidth=0.8)
    )
    fig.text(
        0.07,
        0.032,
        "github.com/Zu67/suspicionbench",
        fontproperties=FP_SANS_RG,
        fontsize=7.6,
        color=FAINT,
        ha="left",
        va="center",
    )

    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, dpi=dpi, facecolor=BG, pad_inches=0)
    plt.close(fig)
    for model, name in MODELS:
        print(name, counts[model])
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
