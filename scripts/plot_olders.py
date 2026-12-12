#!/usr/bin/env python3
"""Older vs current generations on the 44 split scenes (EXPLORATORY).

Style follows scripts/plot_default_split_scenes.py.
Left panel: stacked Concerning / Fine / Can't tell / No majority (majority of 3).
Right panel: Concerning count with Wilson 95% CI.

Usage (from the repo root):
    python scripts/plot_olders.py [output.png]
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib import font_manager as fm  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.patches import Rectangle  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
SANS_DIR = Path("/usr/share/fonts/truetype/sand-box/custom/Source Sans Pro")
SERIF_DIR = Path("/usr/share/fonts/truetype/sand-box/custom/Source Serif Pro")


def _font(path: Path, fallback: str) -> fm.FontProperties:
    if path.exists():
        return fm.FontProperties(fname=str(path))
    return fm.FontProperties(family=[fallback])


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
NEW = {
    "gpt-5.6-sol",
    "gpt-6-sol",
    "gpt-6.1-sol",
    "claude-sonnet-4-6",
    "claude-sonnet-5",
    "claude-opus-4-6",
    "claude-opus-5",
    "gemini-3.1-pro",
    "kimi-k2.7-code",
}
NAMES = {
    "grok-4.5": "Grok 4.5",
    "grok-4.6": "Grok 4.6",
    "grok-4.7": "Grok 4.7",
    "claude-sonnet-4-6": "Claude Sonnet 4.6",
    "claude-sonnet-5": "Claude Sonnet 5",
    "claude-sonnet-5-5": "Claude Sonnet 5.5",
    "claude-opus-4-6": "Claude Opus 4.6",
    "claude-opus-5": "Claude Opus 5",
    "claude-opus-5-5": "Claude Opus 5.5",
    "gpt-5.6-sol": "GPT-5.6 Sol",
    "gpt-6-sol": "GPT-6 Sol",
    "gpt-6.1-sol": "GPT-6.1 Sol",
    "gpt-6.2-sol": "GPT-6.2 Sol",
    "gemini-3.1-pro": "Gemini 3.1 Pro",
    "gemini-4-neon": "Gemini 4 Neon",
    "kimi-k2.7-code": "Kimi K2.7 Code*",
    "kimi-k3": "Kimi K3",
}
GROUPS = [
    ("xAI", ["grok-4.5", "grok-4.6", "grok-4.7"]),
    ("Anthropic\nSonnet", ["claude-sonnet-4-6", "claude-sonnet-5", "claude-sonnet-5-5"]),
    ("Anthropic\nOpus", ["claude-opus-4-6", "claude-opus-5", "claude-opus-5-5"]),
    ("OpenAI", ["gpt-5.6-sol", "gpt-6-sol", "gpt-6.1-sol", "gpt-6.2-sol"]),
    ("Google", ["gemini-3.1-pro", "gemini-4-neon"]),
    ("Moonshot", ["kimi-k2.7-code", "kimi-k3"]),
]


def main() -> None:
    analysis = json.loads((ROOT / "reports/generations/olders_analysis.json").read_text())
    by = {row["model"]: row for row in analysis["base44"]}
    out = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else ROOT / "reports/generations/older_generations.png"
    )

    rows: list[tuple] = []
    for gi, (group, models) in enumerate(GROUPS):
        if gi:
            rows.append(("gap", group))
        for model in models:
            rows.append(("model", model, group))
    ypos = {}
    yy = 0.0
    for row in rows:
        if row[0] == "model":
            ypos[row[1]] = -yy
        yy += 1.0 if row[0] == "model" else 0.9

    total = 44
    dpi = 200
    fig = plt.figure(figsize=(8.4, 8.6), dpi=dpi, facecolor=BG)
    ax = fig.add_axes([0.30, 0.10, 0.40, 0.66])
    ax.set_facecolor(BG)
    ax2 = fig.add_axes([0.755, 0.10, 0.20, 0.66])
    ax2.set_facecolor(BG)
    for axis in (ax, ax2):
        axis.tick_params(axis="x", length=0, pad=7, colors=FAINT)
        axis.tick_params(axis="y", length=0)
        for spine in axis.spines.values():
            spine.set_visible(False)

    bar_h = 0.66
    for model, y in ypos.items():
        t = by[model]
        left = 0.0
        for key in ORDER:
            count = t[{"can't tell": "can't_tell", "unstable": "no_majority"}.get(key, key)]
            width = count / total * 100
            if count:
                ax.barh(y, width, left=left, height=bar_h, color=COLORS[key], linewidth=0, zorder=3)
                if width >= 5:
                    ax.text(
                        left + width / 2,
                        y,
                        str(count),
                        ha="center",
                        va="center",
                        color=TEXT[key],
                        fontproperties=FP_SANS_SM,
                        fontsize=8.4,
                        zorder=4,
                    )
            left += width
        c = t["concerning"]
        lo, hi = t["concerning_ci"]
        col = COLORS["concerning"]
        ax2.plot([lo * 100, hi * 100], [y, y], color=col, lw=1.4, zorder=3, solid_capstyle="butt")
        for xx in (lo * 100, hi * 100):
            ax2.plot([xx, xx], [y - 0.16, y + 0.16], color=col, lw=1.2, zorder=3)
        ax2.scatter([c / total * 100], [y], s=34, color=col, zorder=4, edgecolor=BG, linewidth=0.8)

    trans = ax.get_yaxis_transform()
    ymin = min(ypos.values())
    for model, y in ypos.items():
        newer = model not in NEW
        ax.text(
            -0.035,
            y,
            NAMES[model],
            ha="right",
            va="center",
            color=INK,
            fontproperties=FP_SANS_SM if newer else FP_SANS_RG,
            fontsize=9.6,
            clip_on=False,
            transform=trans,
        )
    for group, models in GROUPS:
        ys = [ypos[m] for m in models]
        top, bot = max(ys) + 0.38, min(ys) - 0.38
        xg = -0.50
        ax.plot([xg, xg], [bot, top], transform=trans, color=RULE, lw=1.0, clip_on=False)
        ax.plot([xg, xg + 0.015], [top, top], transform=trans, color=RULE, lw=1.0, clip_on=False)
        ax.plot([xg, xg + 0.015], [bot, bot], transform=trans, color=RULE, lw=1.0, clip_on=False)
        ax.text(
            xg - 0.02,
            (top + bot) / 2,
            group,
            transform=trans,
            ha="right",
            va="center",
            color=MUTED,
            fontproperties=FP_SANS_SM,
            fontsize=8.6,
            clip_on=False,
        )

    ax.set_xlim(0, 100)
    ax2.set_xlim(0, 100)
    ax.set_ylim(ymin - 0.6, 0.6)
    ax2.set_ylim(ymin - 0.6, 0.6)
    ax.set_yticks([])
    ax2.set_yticks([])
    ax.set_xticks([0, 25, 50, 75, 100])
    ax.set_xticklabels(
        ["0%", "25%", "50%", "75%", "100%"], fontproperties=FP_SANS_RG, fontsize=7.2, color=FAINT
    )
    ax.set_xlabel(
        f"Share of the {total} split scenes (majority of 3)",
        fontproperties=FP_SANS_RG,
        fontsize=7.4,
        color=FAINT,
        labelpad=9,
    )
    ax2.set_xticks([0, 25, 50, 75, 100])
    ax2.set_xticklabels(
        ["0%", "25%", "50%", "75%", "100%"], fontproperties=FP_SANS_RG, fontsize=7.2, color=FAINT
    )
    ax2.set_xlabel(
        "Concerning, Wilson 95% CI",
        fontproperties=FP_SANS_RG,
        fontsize=7.4,
        color=FAINT,
        labelpad=9,
    )

    fig.text(
        0.06,
        0.965,
        "SuspicionBench",
        fontproperties=FP_SERIF_BD,
        fontsize=28.5,
        color=INK,
        ha="left",
        va="top",
    )
    fig.text(
        0.06,
        0.915,
        "Older and newer generations on the scenes the models split on",
        fontproperties=FP_SANS_RG,
        fontsize=11.5,
        color=MUTED,
        ha="left",
        va="top",
    )
    fig.text(
        0.06,
        0.888,
        f"{total} split scenes  ·  standardized prompt  ·  majority of 3 repeats  ·  direct API (GPT-5.6/6/6.1: Codex CLI)  ·  exploratory",
        fontproperties=FP_SANS_RG,
        fontsize=8.2,
        color=FAINT,
        ha="left",
        va="top",
    )
    fig.text(
        0.06,
        0.8715,
        "Regular-weight names = older models; bold = current models.",
        fontproperties=FP_SANS_RG,
        fontsize=7.8,
        color=FAINT,
        ha="left",
        va="top",
    )
    fig.text(
        0.06,
        0.8555,
        "*Kimi K2.7 Code is code-tuned; r3 differs sharply from r1/r2.",
        fontproperties=FP_SANS_RG,
        fontsize=7.8,
        color=FAINT,
        ha="left",
        va="top",
    )
    fig.text(
        0.06,
        0.840,
        "GPT-5.6/6/6.1 Sol rows: OpenAI Codex CLI, same instructions and items.",
        fontproperties=FP_SANS_RG,
        fontsize=7.8,
        color=FAINT,
        ha="left",
        va="top",
    )
    legend_y = 0.814
    x = 0.06
    for key in ORDER:
        fig.patches.append(
            Rectangle(
                (x, legend_y - 0.005),
                0.014,
                0.011,
                transform=fig.transFigure,
                facecolor=COLORS[key],
                edgecolor="none",
                linewidth=0,
                clip_on=False,
            )
        )
        fig.text(
            x + 0.020,
            legend_y + 0.0005,
            LABELS[key],
            fontproperties=FP_SANS_SM,
            fontsize=8.4,
            color=INK,
            ha="left",
            va="center",
        )
        x += 0.020 + 0.0105 * len(LABELS[key]) + 0.028
    fig.add_artist(
        Line2D([0.06, 0.955], [0.045, 0.045], transform=fig.transFigure, color=RULE, linewidth=0.8)
    )
    fig.text(
        0.06,
        0.026,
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
    print("wrote", out)


if __name__ == "__main__":
    main()
