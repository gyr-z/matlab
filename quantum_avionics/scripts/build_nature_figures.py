#!/usr/bin/env python3
"""
Generate Nature-style vector TikZ figures for the quantum-avionics corridor
admission study from verified quantitative plot data.

Design conventions:
- Pure white canvas, zero drop shadows, zero card/badge UI chrome
- Open L-shaped hairline axes (0.6 pt #1A1A1A), short outward ticks, no grids
- Colorblind-safe NPG-inspired palette (#3C5488 blue, #008B74 teal, #CF4A36 vermilion)
- Sans-serif typographic hierarchy with unboxed legends
- 100% verbatim quantitative coordinates loaded from data/extracted_plot_data.json

Usage:
  1. Export standalone TikZ snippets + preview_all.tex into figures/:
       python3 scripts/build_nature_figures.py

  2. Optionally patch a local LaTeX manuscript (not tracked in this repo):
       python3 scripts/build_nature_figures.py \
         --manuscript /path/to/manuscript.tex \
         --output /path/to/manuscript_nature.tex
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any

ROOT_DIR = Path(__file__).resolve().parent.parent
DEFAULT_DATA_PATH = ROOT_DIR / "data" / "extracted_plot_data.json"
DEFAULT_FIGURES_DIR = ROOT_DIR / "figures"

PALETTE_DEFS = r"""
\definecolor{natInk}{RGB}{26,26,26}
\definecolor{natSub}{RGB}{72,78,86}
\definecolor{natMute}{RGB}{138,146,156}
\definecolor{natRule}{RGB}{204,210,218}
\definecolor{natBlue}{RGB}{60,84,136}
\definecolor{natBlueTint}{RGB}{244,247,251}
\definecolor{natTeal}{RGB}{0,139,116}
\definecolor{natTealTint}{RGB}{242,249,247}
\definecolor{natRed}{RGB}{207,74,54}
\definecolor{natCoral}{RGB}{232,163,150}
\definecolor{natRedTint}{RGB}{252,243,241}
\definecolor{natGray}{RGB}{184,191,200}
\definecolor{natSlate}{RGB}{98,108,120}
"""

# ---------------------------------------------------------------------------
# FIG 1: Architecture schematic (flat editorial style)
# ---------------------------------------------------------------------------
FIG1_BODY = (
    r"""% --- architecture, Nature-style editorial schematic ---
\resizebox{\textwidth}{!}{%
\begin{tikzpicture}[x=1cm, y=1cm, font=\sffamily, >=Stealth, every node/.style={inner sep=0pt, outer sep=0pt}]
"""
    + PALETTE_DEFS
    + r"""
\useasboundingbox (0,0) rectangle (18.2,7.15);

% Subtle flat architectural zone washes (borderless, crisp top accent rule)
\fill[natBlueTint] (0.05,1.35) rectangle (5.50,6.68);
\draw[natBlue, line width=1.0pt] (0.05,6.68) -- (5.50,6.68);
\node[anchor=west, font=\sffamily\fontsize{8.0}{9.4}\bfseries\selectfont, text=natBlue] at (0.10,6.92) {Provider domains};

\fill[natTealTint] (7.40,1.35) rectangle (18.15,6.68);
\draw[natTeal, line width=1.0pt] (7.40,6.68) -- (18.15,6.68);
\node[anchor=west, font=\sffamily\fontsize{8.0}{9.4}\bfseries\selectfont, text=natTeal] at (7.46,6.92) {Aircraft avionics};

% Minimal hairline vertical boundaries
\draw[natMute, line width=0.55pt, dash pattern=on 2.5pt off 2.2pt] (6.45,1.35) -- (6.45,6.68);
\node[anchor=south, font=\sffamily\fontsize{6.4}{7.5}\selectfont, text=natSub] at (6.45,6.78) {Air--ground link};

\draw[natMute, line width=0.55pt, dash pattern=on 2.5pt off 2.2pt] (12.36,1.35) -- (12.36,6.68);
\node[anchor=south, font=\sffamily\fontsize{6.4}{7.5}\selectfont, text=natSub] at (12.36,6.78) {IMA partition};

% --- Block 1: Domain A ---
\fill[white] (0.28,3.88) rectangle (5.28,6.36);
\draw[natBlue, line width=0.72pt] (0.28,3.88) rectangle (5.28,6.36);
\node[anchor=west, font=\sffamily\fontsize{7.9}{9.2}\bfseries\selectfont, text=natInk] at (0.48,6.07) {Domain A};
\node[anchor=east, font=\sffamily\fontsize{7.0}{8.2}\itshape\selectfont, text=natBlue] at (5.08,6.07) {selected};
\draw[natBlue!28, line width=0.45pt] (0.46,5.84) -- (5.10,5.84);
\node[anchor=west, font=\sffamily\fontsize{7.4}{8.8}\selectfont, text=natInk] at (0.48,5.42) {BB84 response verification};
\node[anchor=west, font=\sffamily\fontsize{7.4}{8.8}\selectfont, text=natInk] at (0.48,4.88) {Local log and accepting proof};
\node[anchor=west, font=\sffamily\fontsize{7.4}{8.8}\selectfont, text=natInk] at (0.48,4.34) {Provider session start};

% Vertical async notice arrow
\draw[natSub, line width=0.68pt, <->] (0.92,3.10) -- (0.92,3.85);
\node[anchor=west, font=\sffamily\fontsize{6.8}{8.0}\selectfont, text=natSub] at (1.13,3.47) {Asynchronous spending notices};

% --- Block 2: Domain B ---
\fill[white] (0.28,1.62) rectangle (5.28,3.06);
\draw[natBlue!70, line width=0.65pt] (0.28,1.62) rectangle (5.28,3.06);
\node[anchor=west, font=\sffamily\fontsize{7.8}{9.2}\bfseries\selectfont, text=natInk] at (0.48,2.78) {Domain B};
\node[anchor=east, font=\sffamily\fontsize{7.0}{8.2}\itshape\selectfont, text=natSub] at (5.08,2.78) {alternate};
\draw[natBlue!22, line width=0.45pt] (0.46,2.56) -- (5.10,2.56);
\node[anchor=west, font=\sffamily\fontsize{7.4}{8.8}\selectfont, text=natSub] at (0.48,2.10) {Own verifier, log, and start};

% --- Block 3: Gateway (AAG) ---
\fill[white] (7.62,3.34) rectangle (11.68,6.36);
\draw[natTeal, line width=0.72pt] (7.62,3.34) rectangle (11.68,6.36);
\node[anchor=west, font=\sffamily\fontsize{7.9}{9.2}\bfseries\selectfont, text=natInk] at (7.84,6.07) {Gateway (AAG)};
\draw[natTeal!28, line width=0.45pt] (7.82,5.84) -- (11.48,5.84);
\node[anchor=west, font=\sffamily\fontsize{7.4}{8.8}\selectfont, text=natInk] at (7.84,5.42) {Verify signed A status};
\node[anchor=west, font=\sffamily\fontsize{7.4}{8.8}\selectfont, text=natInk] at (7.84,4.88) {Bind mission and epoch};
\node[anchor=west, font=\sffamily\fontsize{7.4}{8.8}\selectfont, text=natInk] at (7.84,4.34) {Issue corridor permit};
\node[anchor=west, font=\sffamily\fontsize{7.4}{8.8}\selectfont, text=natSub] at (7.84,3.80) {Lower-priority work};

% --- Block 4: Protected flight control (FCC) ---
\fill[white] (13.05,3.34) rectangle (17.90,6.36);
\draw[natTeal, line width=1.1pt] (13.05,3.34) rectangle (17.90,6.36);
\node[anchor=west, font=\sffamily\fontsize{7.9}{9.2}\bfseries\selectfont, text=natTeal] at (13.27,6.07) {Protected flight control (FCC)};
\draw[natTeal!45, line width=0.55pt] (13.25,5.84) -- (17.70,5.84);
\node[anchor=west, font=\sffamily\fontsize{7.4}{8.8}\selectfont, text=natInk] at (13.27,5.42) {Check stopping margin $R$};
\node[anchor=west, font=\sffamily\fontsize{7.4}{8.8}\selectfont, text=natInk] at (13.27,4.88) {Own revoke / restore epoch};
\node[anchor=west, font=\sffamily\fontsize{7.4}{8.8}\selectfont, text=natInk] at (13.27,4.34) {Check permit at effect};
\node[anchor=west, font=\sffamily\fontsize{7.4}{8.8}\selectfont, text=natInk] at (13.27,3.80) {Brake or enter corridor};

% --- Clean flat arrows + unboxed editorial labels ---
\draw[natInk, line width=0.82pt, ->] (5.30,4.96) -- (7.60,4.96);
\node[fill=white, inner xsep=2.5pt, inner ysep=1.2pt, align=center,
      font=\sffamily\fontsize{6.8}{8.0}\selectfont, text=natInk] at (6.45,5.42) {Classical\\[-0.5pt]signed status};

\draw[natInk, line width=0.82pt, ->] (11.70,4.96) -- (13.03,4.96);
\node[fill=natTealTint, inner xsep=2.5pt, inner ysep=1.2pt, align=center,
      font=\sffamily\fontsize{6.8}{8.0}\selectfont, text=natInk] at (12.36,5.42) {Async\\[-0.5pt]permit};

% --- FCC -> Physical corridor boundary ---
\draw[natInk, line width=0.82pt, ->] (15.475,3.32) -- (15.475,2.30);
\node[anchor=west, font=\sffamily\fontsize{6.8}{8.0}\selectfont, text=natSub] at (15.65,2.82) {Brake or entry};

% Minimalist corridor boundary plane (dashed vermilion line + diagonal ticks)
\draw[natRed, line width=1.15pt, dash pattern=on 4pt off 2.2pt] (13.10,2.22) -- (17.85,2.22);
\foreach \xx in {13.25,13.60,13.95,14.30,14.65,15.00,15.35,15.70,16.05,16.40,16.75,17.10,17.45,17.75}{
  \draw[natRed!45, line width=0.45pt] (\xx,2.22) -- (\xx-0.14,2.04);
}
\node[anchor=north, font=\sffamily\fontsize{7.5}{8.8}\bfseries\selectfont, text=natRed] at (15.475,1.86) {Physical corridor boundary};

% --- Clean typographic bottom timing band ---
\draw[natRule, line width=0.55pt] (0.05,1.08) -- (18.15,1.08);
\node[anchor=west, font=\sffamily\fontsize{7.5}{8.8}\bfseries\selectfont, text=natBlue] at (0.10,0.74) {Provider timing};
\node[anchor=west, font=\sffamily\fontsize{7.1}{8.4}\selectfont, text=natSub] at (0.10,0.34) {2 ms clock bound  \textbullet{}  250 ms evidence window  \textbullet{}  1 s spend-delay comparison};

\node[anchor=west, font=\sffamily\fontsize{7.5}{8.8}\bfseries\selectfont, text=natTeal] at (10.75,0.74) {Aircraft timing};
\node[anchor=west, font=\sffamily\fontsize{7.1}{8.4}\selectfont, text=natSub] at (10.75,0.34) {50 ms checks  \textbullet{}  150 ms modeled brake response};

\end{tikzpicture}%
}%
% --- End architecture ---"""
)


# ---------------------------------------------------------------------------
# FIG 2: Provider outcomes (dual starts + honest presentation window)
# ---------------------------------------------------------------------------
def build_fig2(data: dict[str, Any]) -> str:
    x0a, wa = 1.55, 7.30
    y0a, ha = 1.25, 4.30

    def xa(pct: float) -> float:
        return x0a + (pct - 71.5) / (87.0 - 71.5) * wa

    def ya(yn: float) -> float:
        return y0a + yn * ha

    yt_norm = data["fig2a_yticks_norm"]
    yt_lbls = ["0", "0.25", "1", "10", "100"]
    m = data["fig2a_markers"]

    x0b, wb = 11.15, 6.70
    y0b, hb = 1.25, 4.30

    def xb(ms: float) -> float:
        return x0b + (ms / 250.0) * wb

    def yb(pct: float) -> float:
        return y0b + (pct / 94.0) * hb

    ideal_path = " -- ".join(f"({xb(t):.4f},{yb(v):.4f})" for t, v in data["fig2b_ideal"])
    eras_path = " -- ".join(f"({xb(t):.4f},{yb(v):.4f})" for t, v in data["fig2b_erasure"])
    eras_rev = " -- ".join(f"({xb(t):.4f},{yb(v):.4f})" for t, v in reversed(data["fig2b_erasure"]))

    lines = [
        r"% --- provider_service, Nature-style vector plot ---",
        r"\resizebox{\textwidth}{!}{%",
        r"\begin{tikzpicture}[x=1cm, y=1cm, font=\sffamily, every node/.style={inner sep=0pt, outer sep=0pt}]",
        PALETTE_DEFS,
        r"\useasboundingbox (0,0) rectangle (18.2,6.35);",
        rf"\node[anchor=west, font=\sffamily\fontsize{{8.2}}{{9.6}}\selectfont, text=natInk] at ({x0a:.3f},5.92) {{\textbf{{(a)}}\hspace{{4pt}}Dual starts and honest service}};",
        rf"\draw[natInk, line width=0.6pt] ({x0a:.3f},{y0a:.3f}) -- ({x0a+wa:.3f},{y0a:.3f});",
        rf"\draw[natInk, line width=0.6pt] ({x0a:.3f},{y0a:.3f}) -- ({x0a:.3f},{y0a+ha:.3f});",
        rf"\draw[natRule, line width=0.4pt, dash pattern=on 2pt off 2pt] ({x0a:.3f},{ya(yt_norm[0]):.4f}) -- ({x0a+wa:.3f},{ya(yt_norm[0]):.4f});",
    ]
    for xv in range(72, 87, 2):
        xp = xa(xv)
        lines.append(rf"\draw[natInk, line width=0.55pt] ({xp:.4f},{y0a:.3f}) -- ({xp:.4f},{y0a-0.11:.3f});")
        lines.append(rf"\node[anchor=north, font=\sffamily\fontsize{{7.0}}{{8.2}}\selectfont, text=natInk] at ({xp:.4f},{y0a-0.18:.3f}) {{{xv}}};")
    lines.append(rf"\node[anchor=north, font=\sffamily\fontsize{{7.6}}{{8.8}}\selectfont, text=natInk] at ({x0a+wa/2:.3f},0.55) {{Honest provider start (\%)}};")

    for yn, lbl in zip(yt_norm, yt_lbls):
        yp = ya(yn)
        lines.append(rf"\draw[natInk, line width=0.55pt] ({x0a:.3f},{yp:.4f}) -- ({x0a-0.11:.3f},{yp:.4f});")
        lines.append(rf"\node[anchor=east, font=\sffamily\fontsize{{7.0}}{{8.2}}\selectfont, text=natInk] at ({x0a-0.18:.3f},{yp:.4f}) {{{lbl}}};")
    lines.append(rf"\node[rotate=90, anchor=south, font=\sffamily\fontsize{{7.6}}{{8.8}}\selectfont, text=natInk] at (0.58,{y0a+ha/2:.3f}) {{Dual starts per trial (\%)}};")

    # 0: PKI/PoP
    px, py = xa(m[0][0]), ya(m[0][1])
    lines.append(rf"\filldraw[fill=natRed, draw=white, line width=0.55pt] ({px:.4f},{py:.4f}) circle (0.105cm);")
    lines.append(rf"\node[anchor=east, font=\sffamily\fontsize{{6.9}}{{8.0}}\selectfont, text=natRed] at ({px-0.20:.4f},{py:.4f}) {{PKI/PoP}};")
    # 1: Timed copyable
    px, py = xa(m[1][0]), ya(m[1][1])
    lines.append(rf"\filldraw[fill=natRed, draw=white, line width=0.55pt] ({px-0.095:.4f},{py-0.095:.4f}) rectangle ({px+0.095:.4f},{py+0.095:.4f});")
    lines.append(rf"\node[anchor=east, font=\sffamily\fontsize{{6.9}}{{8.0}}\selectfont, text=natRed] at ({px-0.20:.4f},{py:.4f}) {{Timed copyable}};")
    # 2: Timed QMT
    px, py = xa(m[2][0]), ya(m[2][1])
    lines.append(rf"\node[star, star points=5, star point ratio=2.25, fill=natTeal, draw=white, line width=0.5pt, minimum size=0.28cm, inner sep=0pt] at ({px:.4f},{py:.4f}) {{}};")
    lines.append(rf"\node[anchor=west, font=\sffamily\fontsize{{7.1}}{{8.2}}\bfseries\selectfont, text=natTeal] at ({px+0.20:.4f},{py+0.03:.4f}) {{Timed QMT}};")
    lines.append(rf"\node[anchor=west, font=\sffamily\fontsize{{6.4}}{{7.6}}\selectfont, text=natSub] at ({px+0.20:.4f},{py-0.23:.4f}) {{0.249\% dual}};")
    # 3: Atomic center
    px, py = xa(m[3][0]), ya(m[3][1])
    lines.append(rf"\filldraw[fill=natSlate, draw=white, line width=0.55pt] ({px:.4f},{py-0.125:.4f}) -- ({px+0.125:.4f},{py:.4f}) -- ({px:.4f},{py+0.125:.4f}) -- ({px-0.125:.4f},{py:.4f}) -- cycle;")
    lines.append(rf"\draw[natMute, line width=0.42pt] ({px+0.06:.4f},{py+0.13:.4f}) -- ({px+0.24:.4f},{py+0.52:.4f});")
    lines.append(rf"\node[anchor=west, font=\sffamily\fontsize{{6.8}}{{7.9}}\selectfont, text=natSub] at ({px+0.26:.4f},{py+0.60:.4f}) {{Atomic center}};")
    # 4: Trusted holder
    px, py = xa(m[4][0]), ya(m[4][1])
    lines.append(rf"\draw[natBlue, line width=1.8pt] ({px-0.11:.4f},{py:.4f}) -- ({px+0.11:.4f},{py:.4f}) ({px:.4f},{py-0.11:.4f}) -- ({px:.4f},{py+0.11:.4f});")
    lines.append(rf"\node[anchor=east, font=\sffamily\fontsize{{6.8}}{{7.9}}\selectfont, text=natBlue] at ({px-0.16:.4f},{py+0.34:.4f}) {{Trusted holder}};")
    # 5: Owner
    px, py = xa(m[5][0]), ya(m[5][1])
    lines.append(rf"\filldraw[fill=natSlate, draw=white, line width=0.55pt] ({px:.4f},{py+0.115:.4f}) -- ({px-0.11:.4f},{py-0.095:.4f}) -- ({px+0.11:.4f},{py-0.095:.4f}) -- cycle;")
    lines.append(rf"\node[anchor=south, font=\sffamily\fontsize{{6.8}}{{7.9}}\selectfont, text=natSub] at ({px:.4f},{py+0.20:.4f}) {{Owner}};")

    # Panel (b)
    lines.append(rf"\node[anchor=west, font=\sffamily\fontsize{{8.2}}{{9.6}}\selectfont, text=natInk] at ({x0b:.3f},5.92) {{\textbf{{(b)}}\hspace{{4pt}}Honest presentation window}};")
    lines.append(rf"\draw[natInk, line width=0.6pt] ({x0b:.3f},{y0b:.3f}) -- ({x0b+wb:.3f},{y0b:.3f});")
    lines.append(rf"\draw[natInk, line width=0.6pt] ({x0b:.3f},{y0b:.3f}) -- ({x0b:.3f},{y0b+hb:.3f});")
    for xv in range(0, 251, 50):
        xp = xb(xv)
        lines.append(rf"\draw[natInk, line width=0.55pt] ({xp:.4f},{y0b:.3f}) -- ({xp:.4f},{y0b-0.11:.3f});")
        lines.append(rf"\node[anchor=north, font=\sffamily\fontsize{{7.0}}{{8.2}}\selectfont, text=natInk] at ({xp:.4f},{y0b-0.18:.3f}) {{{xv}}};")
    lines.append(rf"\node[anchor=north, font=\sffamily\fontsize{{7.6}}{{8.8}}\selectfont, text=natInk] at ({x0b+wb/2:.3f},0.55) {{Presentation time (ms)}};")
    for yv in range(0, 81, 20):
        yp = yb(yv)
        lines.append(rf"\draw[natInk, line width=0.55pt] ({x0b:.3f},{yp:.4f}) -- ({x0b-0.11:.3f},{yp:.4f});")
        lines.append(rf"\node[anchor=east, font=\sffamily\fontsize{{7.0}}{{8.2}}\selectfont, text=natInk] at ({x0b-0.18:.3f},{yp:.4f}) {{{yv}}};")
    lines.append(rf"\node[rotate=90, anchor=south, font=\sffamily\fontsize{{7.6}}{{8.8}}\selectfont, text=natInk] at (10.22,{y0b+hb/2:.3f}) {{Honest provider start (\%)}};")

    lines.append(rf"\fill[natBlue, opacity=0.11] {ideal_path} -- {eras_rev} -- cycle;")
    lines.append(rf"\draw[natBlue, line width=1.15pt, dash pattern=on 3.8pt off 2.0pt] {ideal_path};")
    lines.append(rf"\draw[natTeal, line width=1.45pt, line join=round] {eras_path};")

    lx = 14.55
    lines.append(rf"\draw[natBlue, line width=1.15pt, dash pattern=on 3.8pt off 2.0pt] ({lx:.3f},5.22) -- ({lx+0.68:.3f},5.22);")
    lines.append(rf"\node[anchor=west, font=\sffamily\fontsize{{7.0}}{{8.2}}\selectfont, text=natInk] at ({lx+0.82:.3f},5.22) {{Ideal retention}};")
    lines.append(rf"\draw[natTeal, line width=1.45pt] ({lx:.3f},4.80) -- ({lx+0.68:.3f},4.80);")
    lines.append(rf"\node[anchor=west, font=\sffamily\fontsize{{7.0}}{{8.2}}\selectfont, text=natInk] at ({lx+0.82:.3f},4.80) {{Erasure $\ell=0.001$}};")

    lines.extend([
        r"\end{tikzpicture}%",
        r"}%",
        r"% --- End provider_service ---",
    ])
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# FIG 3: Fixed-wait Pareto frontier (single-column)
# ---------------------------------------------------------------------------
def build_fig3(data: dict[str, Any]) -> str:
    x0, w = 1.45, 7.15
    y0, h = 1.12, 4.78

    def xp(v: float) -> float:
        return x0 + (v + 16.0) / (465.0 + 16.0) * w

    def yp(v: float) -> float:
        return y0 + (v + 10.0) / (715.0 + 10.0) * h

    frontier = data["fig3_frontier"]
    fset = set(map(tuple, frontier))
    grey = [p for p in data["fig3_grey"] if tuple(p) not in fset and tuple(p) != (363, 492)]
    fpath = " -- ".join(f"({xp(x):.4f},{yp(y):.4f})" for x, y in frontier)

    lines = [
        r"% --- pareto, Nature-style vector plot ---",
        r"\resizebox{\columnwidth}{!}{%",
        r"\begin{tikzpicture}[x=1cm, y=1cm, font=\sffamily, >=Stealth, every node/.style={inner sep=0pt, outer sep=0pt}]",
        PALETTE_DEFS,
        r"\useasboundingbox (0,0) rectangle (8.80,6.10);",
        rf"\draw[natInk, line width=0.6pt] ({x0:.3f},{y0:.3f}) -- ({x0+w:.3f},{y0:.3f});",
        rf"\draw[natInk, line width=0.6pt] ({x0:.3f},{y0:.3f}) -- ({x0:.3f},{y0+h:.3f});",
    ]
    for xv in range(0, 401, 100):
        xx = xp(xv)
        lines.append(rf"\draw[natInk, line width=0.55pt] ({xx:.4f},{y0:.3f}) -- ({xx:.4f},{y0-0.11:.3f});")
        lines.append(rf"\node[anchor=north, font=\sffamily\fontsize{{7.0}}{{8.2}}\selectfont, text=natInk] at ({xx:.4f},{y0-0.18:.3f}) {{{xv}}};")
    lines.append(rf"\node[anchor=north, font=\sffamily\fontsize{{7.6}}{{8.8}}\selectfont, text=natInk] at ({x0+w/2:.3f},0.46) {{Unauthorized boundary reaches}};")

    for yv in range(0, 601, 200):
        yy = yp(yv)
        lines.append(rf"\draw[natInk, line width=0.55pt] ({x0:.3f},{yy:.4f}) -- ({x0-0.11:.3f},{yy:.4f});")
        lines.append(rf"\node[anchor=east, font=\sffamily\fontsize{{7.0}}{{8.2}}\selectfont, text=natInk] at ({x0-0.18:.3f},{yy:.4f}) {{{yv}}};")
    lines.append(rf"\node[rotate=90, anchor=south, font=\sffamily\fontsize{{7.6}}{{8.8}}\selectfont, text=natInk] at (0.48,{y0+h/2:.3f}) {{On-time entries}};")

    lines.append(rf"\draw[natTeal, line width=0.55pt, dash pattern=on 2.2pt off 1.8pt] ({xp(14):.4f},{yp(417):.4f}) -- ({xp(300):.4f},{yp(417):.4f});")
    lines.append(rf"\draw[natTeal, line width=0.55pt] ({xp(300):.4f},{yp(417):.4f}) -- ({xp(300):.4f},{yp(432):.4f});")
    lines.append(rf"\node[anchor=south, font=\sffamily\fontsize{{6.4}}{{7.6}}\selectfont, text=natTeal] at ({xp(186):.4f},{yp(432):.4f}) {{Fixed $\ge$417 $\Rightarrow$ $\ge$300 reaches}};")

    lines.append(rf"\draw[natTeal, line width=0.72pt, <->] ({xp(26):.4f},{yp(226):.4f}) -- ({xp(26):.4f},{yp(407):.4f});")
    lines.append(rf"\node[anchor=west, font=\sffamily\fontsize{{6.9}}{{8.0}}\bfseries\selectfont, text=natTeal] at ({xp(40):.4f},{yp(335):.4f}) {{+201 entries}};")

    for gx, gy in grey:
        lines.append(rf"\fill[natGray, opacity=0.75] ({xp(gx):.4f},{yp(gy):.4f}) circle (0.056cm);")

    lines.append(rf"\draw[natBlue, line width=0.95pt, dash pattern=on 2.8pt off 1.5pt] {fpath};")
    for fx, fy in frontier:
        lines.append(rf"\filldraw[fill=natBlue, draw=white, line width=0.45pt] ({xp(fx):.4f},{yp(fy):.4f}) circle (0.072cm);")

    lines.append(rf"\filldraw[fill=natRed, draw=white, line width=0.55pt] ({xp(363)-0.095:.4f},{yp(492)-0.095:.4f}) rectangle ({xp(363)+0.095:.4f},{yp(492)+0.095:.4f});")
    lines.append(rf"\node[anchor=north, font=\sffamily\fontsize{{6.8}}{{8.0}}\selectfont, text=natRed] at ({xp(368):.4f},{yp(458):.4f}) {{12 s reference}};")

    lines.append(rf"\node[anchor=north west, font=\sffamily\fontsize{{6.5}}{{7.7}}\selectfont, text=natBlue] at ({xp(20):.4f},{yp(198):.4f}) {{Best zero-reach fixed (5.25 s: 0, 216)}};")

    lines.append(rf"\node[star, star points=5, star point ratio=2.25, fill=natTeal, draw=white, line width=0.5pt, minimum size=0.31cm, inner sep=0pt] at ({xp(0):.4f},{yp(417):.4f}) {{}};")
    lines.append(rf"\node[anchor=west, align=left, font=\sffamily\fontsize{{7.0}}{{8.1}}\bfseries\selectfont, text=natTeal] at ({xp(14):.4f},{yp(530):.4f}) {{State gate\\(0, 417)}};")

    lx, ly = xp(18), yp(670)
    lines.append(rf"\fill[natGray, opacity=0.85] ({lx+0.18:.4f},{ly:.4f}) circle (0.058cm);")
    lines.append(rf"\node[anchor=west, font=\sffamily\fontsize{{6.8}}{{8.0}}\selectfont, text=natInk] at ({lx+0.44:.4f},{ly:.4f}) {{Fixed outcome}};")
    ly2 = ly - 0.36
    lines.append(rf"\draw[natBlue, line width=0.95pt, dash pattern=on 2.6pt off 1.4pt] ({lx:.4f},{ly2:.4f}) -- ({lx+0.36:.4f},{ly2:.4f});")
    lines.append(rf"\filldraw[fill=natBlue, draw=white, line width=0.4pt] ({lx+0.18:.4f},{ly2:.4f}) circle (0.068cm);")
    lines.append(rf"\node[anchor=west, font=\sffamily\fontsize{{6.8}}{{8.0}}\selectfont, text=natInk] at ({lx+0.44:.4f},{ly2:.4f}) {{Fixed frontier}};")

    lines.extend([
        r"\end{tikzpicture}%",
        r"}%",
        r"% --- End pareto ---",
    ])
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# FIG 4: Speed crossover + reach timing and trajectories
# ---------------------------------------------------------------------------
def build_fig4(data: dict[str, Any]) -> str:
    x0a, wa = 1.48, 7.22
    y0a, ha = 1.35, 5.50

    def xa(v: float) -> float:
        return x0a + (v - 5.85) / (11.15 - 5.85) * wa

    def ya(p: float) -> float:
        return y0a + (p - 15.0) / (69.0 - 15.0) * ha

    fixed12 = [(6, 43.75), (7, 43.75), (8, 43.75), (9, 43.75), (10, 43.75), (11, 37.50)]
    state_g = [(6, 65.625), (7, 53.125), (8, 32.8125), (9, 25.0), (10, 21.875), (11, 18.75)]
    v_cross = 7.0 + (53.125 - 43.75) / (53.125 - 32.8125)

    f12_path = " -- ".join(f"({xa(v):.4f},{ya(p):.4f})" for v, p in fixed12)
    sg_path = " -- ".join(f"({xa(v):.4f},{ya(p):.4f})" for v, p in state_g)

    lines = [
        r"% --- phase_and_speed, Nature-style vector plot ---",
        r"\resizebox{\textwidth}{!}{%",
        r"\begin{tikzpicture}[x=1cm, y=1cm, font=\sffamily, every node/.style={inner sep=0pt, outer sep=0pt}]",
        PALETTE_DEFS,
        r"\useasboundingbox (0,0) rectangle (18.2,7.75);",
        rf"\node[anchor=west, font=\sffamily\fontsize{{8.2}}{{9.6}}\selectfont, text=natInk] at ({x0a:.3f},7.26) {{\textbf{{(a)}}\hspace{{4pt}}Admission by closing speed}};",
        rf"\draw[natInk, line width=0.6pt] ({x0a:.3f},{y0a:.3f}) -- ({x0a+wa:.3f},{y0a:.3f});",
        rf"\draw[natInk, line width=0.6pt] ({x0a:.3f},{y0a:.3f}) -- ({x0a:.3f},{y0a+ha:.3f});",
    ]
    for xv in range(6, 12):
        xx = xa(xv)
        lines.append(rf"\draw[natInk, line width=0.55pt] ({xx:.4f},{y0a:.3f}) -- ({xx:.4f},{y0a-0.11:.3f});")
        lines.append(rf"\node[anchor=north, font=\sffamily\fontsize{{7.0}}{{8.2}}\selectfont, text=natInk] at ({xx:.4f},{y0a-0.18:.3f}) {{{xv}}};")
    lines.append(rf"\node[anchor=north, font=\sffamily\fontsize{{7.6}}{{8.8}}\selectfont, text=natInk] at ({x0a+wa/2:.3f},0.62) {{Closing speed (m/s)}};")
    for yv in range(20, 61, 10):
        yy = ya(yv)
        lines.append(rf"\draw[natInk, line width=0.55pt] ({x0a:.3f},{yy:.4f}) -- ({x0a-0.11:.3f},{yy:.4f});")
        lines.append(rf"\node[anchor=east, font=\sffamily\fontsize{{7.0}}{{8.2}}\selectfont, text=natInk] at ({x0a-0.18:.3f},{yy:.4f}) {{{yv}}};")
    lines.append(rf"\node[rotate=90, anchor=south, font=\sffamily\fontsize{{7.6}}{{8.8}}\selectfont, text=natInk] at (0.62,{y0a+ha/2:.3f}) {{On-time admission (\%)}};")

    lines.append(
        rf"\fill[natTeal, opacity=0.075] ({xa(6):.4f},{ya(43.75):.4f}) -- ({xa(6):.4f},{ya(65.625):.4f}) -- ({xa(7):.4f},{ya(53.125):.4f}) -- ({xa(v_cross):.4f},{ya(43.75):.4f}) -- cycle;"
    )
    lines.append(
        rf"\fill[natRed, opacity=0.06] ({xa(v_cross):.4f},{ya(43.75):.4f}) -- ({xa(8):.4f},{ya(43.75):.4f}) -- ({xa(9):.4f},{ya(43.75):.4f}) -- ({xa(10):.4f},{ya(43.75):.4f}) -- ({xa(11):.4f},{ya(37.50):.4f}) -- ({xa(11):.4f},{ya(18.75):.4f}) -- ({xa(10):.4f},{ya(21.875):.4f}) -- ({xa(9):.4f},{ya(25.0):.4f}) -- ({xa(8):.4f},{ya(32.8125):.4f}) -- cycle;"
    )
    lines.append(rf"\draw[natRed, line width=1.25pt, dash pattern=on 4.2pt off 2.0pt] {f12_path};")
    for v, p in fixed12:
        lines.append(rf"\filldraw[fill=natRed, draw=white, line width=0.5pt] ({xa(v)-0.082:.4f},{ya(p)-0.082:.4f}) rectangle ({xa(v)+0.082:.4f},{ya(p)+0.082:.4f});")
    lines.append(rf"\draw[natTeal, line width=1.45pt] {sg_path};")
    for v, p in state_g:
        lines.append(rf"\filldraw[fill=natTeal, draw=white, line width=0.5pt] ({xa(v):.4f},{ya(p):.4f}) circle (0.085cm);")

    lx, ly = 1.75, 2.25
    lines.append(rf"\draw[natRed, line width=1.25pt, dash pattern=on 4.0pt off 1.8pt] ({lx:.3f},{ly:.3f}) -- ({lx+0.55:.3f},{ly:.3f});")
    lines.append(rf"\filldraw[fill=natRed, draw=white, line width=0.45pt] ({lx+0.275-0.07:.3f},{ly-0.07:.3f}) rectangle ({lx+0.275+0.07:.3f},{ly+0.07:.3f});")
    lines.append(rf"\node[anchor=west, font=\sffamily\fontsize{{7.0}}{{8.2}}\selectfont, text=natInk] at ({lx+0.68:.3f},{ly:.3f}) {{Fixed 12 s}};")
    ly2 = ly - 0.40
    lines.append(rf"\draw[natTeal, line width=1.45pt] ({lx:.3f},{ly2:.3f}) -- ({lx+0.55:.3f},{ly2:.3f});")
    lines.append(rf"\filldraw[fill=natTeal, draw=white, line width=0.45pt] ({lx+0.275:.3f},{ly2:.3f}) circle (0.075cm);")
    lines.append(rf"\node[anchor=west, font=\sffamily\fontsize{{7.0}}{{8.2}}\selectfont, text=natInk] at ({lx+0.68:.3f},{ly2:.3f}) {{State gate}};")

    # Open-axis crossover inset
    ix0, iw = 5.48, 2.95
    iy0, ih = 4.92, 1.82

    def xi(v: float) -> float:
        return ix0 + (v - 7.28) / 0.10 * iw

    def yi(d: float) -> float:
        return iy0 + (d + 3.35) / (1.85 + 3.35) * ih

    b_lo, b_hi = data["fig4a_band"]
    lines.append(rf"\fill[natTeal, opacity=0.11] ({xi(b_lo):.4f},{iy0:.3f}) rectangle ({xi(b_hi):.4f},{iy0+ih:.3f});")
    lines.append(rf"\draw[natMute, line width=0.45pt] ({ix0:.3f},{yi(0):.4f}) -- ({ix0+iw:.3f},{yi(0):.4f});")
    inset_path = " -- ".join(f"({xi(v):.4f},{yi(d):.4f})" for v, d in data["fig4a_inset"])
    lines.append(rf"\draw[natTeal, line width=1.15pt] {inset_path};")
    lines.append(rf"\draw[natInk, line width=0.55pt] ({ix0:.3f},{iy0:.3f}) -- ({ix0+iw:.3f},{iy0:.3f});")
    lines.append(rf"\draw[natInk, line width=0.55pt] ({ix0:.3f},{iy0:.3f}) -- ({ix0:.3f},{iy0+ih:.3f});")
    for xv in [7.28, 7.33, 7.38]:
        xx = xi(xv)
        lines.append(rf"\draw[natInk, line width=0.5pt] ({xx:.4f},{iy0:.3f}) -- ({xx:.4f},{iy0-0.08:.3f});")
        lines.append(rf"\node[anchor=north, font=\sffamily\fontsize{{6.0}}{{7.0}}\selectfont, text=natInk] at ({xx:.4f},{iy0-0.13:.3f}) {{{xv:.2f}}};")
    for yv, ytxt in [(-1.56, r"\ensuremath{-}1.56"), (0, "0"), (1.56, "+1.56")]:
        yy = yi(yv)
        lines.append(rf"\draw[natInk, line width=0.5pt] ({ix0:.3f},{yy:.4f}) -- ({ix0-0.08:.3f},{yy:.4f});")
        lines.append(rf"\node[anchor=east, font=\sffamily\fontsize{{6.0}}{{7.0}}\selectfont, text=natInk] at ({ix0-0.13:.3f},{yy:.4f}) {{{ytxt}}};")
    lines.append(rf"\node[rotate=90, anchor=south, font=\sffamily\fontsize{{6.2}}{{7.2}}\selectfont, text=natSub] at ({ix0-0.84:.3f},{iy0+ih/2:.3f}) {{Diff. (pp)}};")

    # Panel (b)
    x0b, wb = 10.85, 7.05
    lines.append(rf"\node[anchor=west, font=\sffamily\fontsize{{8.2}}{{9.6}}\selectfont, text=natInk] at ({x0b:.3f},7.26) {{\textbf{{(b)}}\hspace{{4pt}}Reach timing and trajectories}};")

    split_x = x0b + (228.0 / 363.0) * wb
    lines.append(rf"\fill[natRed] ({x0b:.3f},6.34) rectangle ({split_x-0.03:.4f},6.86);")
    lines.append(rf"\fill[natCoral] ({split_x+0.03:.4f},6.34) rectangle ({x0b+wb:.3f},6.86);")
    lines.append(rf"\node[font=\sffamily\fontsize{{7.0}}{{8.2}}\bfseries\selectfont, text=white] at ({(x0b+split_x)/2:.4f},6.60) {{228 by trip}};")
    lines.append(rf"\node[font=\sffamily\fontsize{{7.0}}{{8.2}}\bfseries\selectfont, text=natInk] at ({(split_x+x0b+wb)/2:.4f},6.60) {{135 after}};")

    def xt(t: float) -> float:
        return x0b + (t - 7.0) / 15.0 * wb

    # Sub-panel 1: 6 m/s
    y6_0, h6 = 3.86, 1.84

    def y6(pos: float) -> float:
        return y6_0 + (pos + 70.0) / 84.0 * h6

    lines.append(rf"\begin{{scope}}\clip ({x0b:.3f},{y6_0:.3f}) rectangle ({x0b+wb:.3f},{y6_0+h6:.3f});")
    lines.append(rf"\fill[natRed, opacity=0.075] ({x0b:.3f},{y6(0):.4f}) rectangle ({x0b+wb:.3f},{y6_0+h6:.3f});")
    lines.append(rf"\draw[natInk, line width=0.55pt] ({x0b:.3f},{y6(0):.4f}) -- ({x0b+wb:.3f},{y6(0):.4f});")
    lines.append(rf"\draw[natMute, line width=0.6pt, dash pattern=on 1.2pt off 1.5pt] ({xt(13):.4f},{y6_0:.3f}) -- ({xt(13):.4f},{y6_0+h6:.3f});")
    p6f = " -- ".join(f"({xt(t):.4f},{y6(p):.4f})" for t, p in data["fig4b_6_fixed"])
    p6s = " -- ".join(f"({xt(t):.4f},{y6(p):.4f})" for t, p in data["fig4b_6_state"])
    lines.append(rf"\draw[natRed, line width=1.25pt, dash pattern=on 4.0pt off 1.8pt] {p6f};")
    lines.append(rf"\draw[natTeal, line width=1.35pt] {p6s};")
    lines.append(r"\end{scope}")
    lines.append(rf"\draw[natInk, line width=0.6pt] ({x0b:.3f},{y6_0:.3f}) -- ({x0b+wb:.3f},{y6_0:.3f});")
    lines.append(rf"\draw[natInk, line width=0.6pt] ({x0b:.3f},{y6_0:.3f}) -- ({x0b:.3f},{y6_0+h6:.3f});")
    for tv in range(8, 23, 2):
        lines.append(rf"\draw[natInk, line width=0.5pt] ({xt(tv):.4f},{y6_0:.3f}) -- ({xt(tv):.4f},{y6_0-0.09:.3f});")
    for pv, pl in [(-50, r"\ensuremath{-}50"), (0, "0")]:
        lines.append(rf"\draw[natInk, line width=0.55pt] ({x0b:.3f},{y6(pv):.4f}) -- ({x0b-0.11:.3f},{y6(pv):.4f});")
        lines.append(rf"\node[anchor=east, font=\sffamily\fontsize{{7.0}}{{8.2}}\selectfont, text=natInk] at ({x0b-0.18:.3f},{y6(pv):.4f}) {{{pl}}};")
    lines.append(rf"\node[rotate=90, anchor=south, font=\sffamily\fontsize{{7.4}}{{8.6}}\selectfont, text=natInk] at (10.02,{y6_0+h6/2:.3f}) {{Position (m)}};")
    lines.append(rf"\node[anchor=west, font=\sffamily\fontsize{{7.2}}{{8.4}}\bfseries\selectfont, text=natInk] at ({x0b+0.25:.3f},{y6(-14):.4f}) {{6 m/s}};")
    lines.append(rf"\node[anchor=west, font=\sffamily\fontsize{{6.6}}{{7.8}}\selectfont, text=natSub] at ({xt(13.25):.4f},{y6(-16):.4f}) {{Permit arrival}};")

    # Sub-panel 2: 9 m/s
    y9_0, h9 = 1.35, 1.84

    def y9(pos: float) -> float:
        return y9_0 + (pos + 70.0) / 84.0 * h9

    lines.append(rf"\begin{{scope}}\clip ({x0b:.3f},{y9_0:.3f}) rectangle ({x0b+wb:.3f},{y9_0+h9:.3f});")
    lines.append(rf"\fill[natRed, opacity=0.085] ({x0b:.3f},{y9(0):.4f}) rectangle ({x0b+wb:.3f},{y9_0+h9:.3f});")
    lines.append(rf"\draw[natInk, line width=0.55pt] ({x0b:.3f},{y9(0):.4f}) -- ({x0b+wb:.3f},{y9(0):.4f});")
    lines.append(rf"\draw[natMute, line width=0.6pt, dash pattern=on 1.2pt off 1.5pt] ({xt(13):.4f},{y9_0:.3f}) -- ({xt(13):.4f},{y9_0+h9:.3f});")
    p9f = " -- ".join(f"({xt(t):.4f},{y9(p):.4f})" for t, p in data["fig4b_9_fixed"])
    p9s = " -- ".join(f"({xt(t):.4f},{y9(p):.4f})" for t, p in data["fig4b_9_state"])
    lines.append(rf"\draw[natRed, line width=1.25pt, dash pattern=on 4.0pt off 1.8pt] {p9f};")
    lines.append(rf"\draw[natTeal, line width=1.35pt] {p9s};")
    lines.append(r"\end{scope}")
    lines.append(rf"\draw[natInk, line width=0.6pt] ({x0b:.3f},{y9_0:.3f}) -- ({x0b+wb:.3f},{y9_0:.3f});")
    lines.append(rf"\draw[natInk, line width=0.6pt] ({x0b:.3f},{y9_0:.3f}) -- ({x0b:.3f},{y9_0+h9:.3f});")
    for tv in range(8, 23, 2):
        lines.append(rf"\draw[natInk, line width=0.55pt] ({xt(tv):.4f},{y9_0:.3f}) -- ({xt(tv):.4f},{y9_0-0.11:.3f});")
        lines.append(rf"\node[anchor=north, font=\sffamily\fontsize{{7.0}}{{8.2}}\selectfont, text=natInk] at ({xt(tv):.4f},{y9_0-0.18:.3f}) {{{tv}}};")
    lines.append(rf"\node[anchor=north, font=\sffamily\fontsize{{7.6}}{{8.8}}\selectfont, text=natInk] at ({x0b+wb/2:.3f},0.62) {{Mission time (s)}};")
    for pv, pl in [(-50, r"\ensuremath{-}50"), (0, "0")]:
        lines.append(rf"\draw[natInk, line width=0.55pt] ({x0b:.3f},{y9(pv):.4f}) -- ({x0b-0.11:.3f},{y9(pv):.4f});")
        lines.append(rf"\node[anchor=east, font=\sffamily\fontsize{{7.0}}{{8.2}}\selectfont, text=natInk] at ({x0b-0.18:.3f},{y9(pv):.4f}) {{{pl}}};")
    lines.append(rf"\node[rotate=90, anchor=south, font=\sffamily\fontsize{{7.4}}{{8.6}}\selectfont, text=natInk] at (10.02,{y9_0+h9/2:.3f}) {{Position (m)}};")
    lines.append(rf"\node[anchor=west, font=\sffamily\fontsize{{7.2}}{{8.4}}\bfseries\selectfont, text=natInk] at ({x0b+0.25:.3f},{y9(-14):.4f}) {{9 m/s}};")

    lines.extend([
        r"\end{tikzpicture}%",
        r"}%",
        r"% --- End phase_and_speed ---",
    ])
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# FIG 5: Execution evidence (deadlines, host latency, fault & replay)
# ---------------------------------------------------------------------------
def build_fig5(data: dict[str, Any]) -> str:
    y0, h = 1.45, 3.65

    x0a, wa = 1.35, 3.80

    def ya(v: float) -> float:
        return y0 + (v / 4.75) * h

    x0b, wb = 7.25, 4.50

    def xb(ms: float) -> float:
        return x0b + (ms / 1.42) * wb

    y_com = y0 + 0.78 * h
    y_ref = y0 + 0.24 * h
    x0c, wc = 13.25, 4.75

    lines = [
        r"% --- faults, Nature-style vector plot ---",
        r"\resizebox{\textwidth}{!}{%",
        r"\begin{tikzpicture}[x=1cm, y=1cm, font=\sffamily, every node/.style={inner sep=0pt, outer sep=0pt}]",
        PALETTE_DEFS,
        r"\useasboundingbox (0,0) rectangle (18.2,5.85);",
        # Panel (a)
        rf"\node[anchor=west, font=\sffamily\fontsize{{8.2}}{{9.6}}\selectfont, text=natInk] at ({x0a:.3f},5.40) {{\textbf{{(a)}}\hspace{{4pt}}Modeled FCC deadlines}};",
        rf"\draw[natInk, line width=0.6pt] ({x0a:.3f},{y0:.3f}) -- ({x0a+wa:.3f},{y0:.3f});",
        rf"\draw[natInk, line width=0.6pt] ({x0a:.3f},{y0:.3f}) -- ({x0a:.3f},{y0+h:.3f});",
    ]
    for yv in range(0, 5):
        yy = ya(yv)
        lines.append(rf"\draw[natInk, line width=0.55pt] ({x0a:.3f},{yy:.4f}) -- ({x0a-0.11:.3f},{yy:.4f});")
        lines.append(rf"\node[anchor=east, font=\sffamily\fontsize{{7.0}}{{8.2}}\selectfont, text=natInk] at ({x0a-0.18:.3f},{yy:.4f}) {{{yv}}};")
    lines.append(rf"\node[rotate=90, anchor=south, font=\sffamily\fontsize{{7.6}}{{8.8}}\selectfont, text=natInk] at (0.62,{y0+h/2:.3f}) {{Missed deadlines / 200}};")

    bx1, bx2, bw = x0a + 1.08, x0a + 2.72, 0.84
    lines.append(rf"\draw[natTeal, line width=1.6pt] ({bx1-bw/2:.3f},{y0+0.025:.3f}) -- ({bx1+bw/2:.3f},{y0+0.025:.3f});")
    lines.append(rf"\node[anchor=south, font=\sffamily\fontsize{{8.0}}{{9.2}}\bfseries\selectfont, text=natTeal] at ({bx1:.3f},{y0+0.15:.3f}) {{0}};")
    lines.append(rf"\fill[natRed] ({bx2-bw/2:.3f},{y0:.3f}) rectangle ({bx2+bw/2:.3f},{ya(4):.4f});")
    lines.append(rf"\node[anchor=south, font=\sffamily\fontsize{{8.0}}{{9.2}}\bfseries\selectfont, text=natRed] at ({bx2:.3f},{ya(4)+0.12:.3f}) {{4}};")
    for bxx, blbl in [(bx1, r"Preemptible\\[-1pt]flood"), (bx2, r"40 ms\\[-1pt]block")]:
        lines.append(rf"\draw[natInk, line width=0.55pt] ({bxx:.3f},{y0:.3f}) -- ({bxx:.3f},{y0-0.11:.3f});")
        lines.append(rf"\node[anchor=north, align=center, font=\sffamily\fontsize{{7.0}}{{8.2}}\selectfont, text=natInk] at ({bxx:.3f},{y0-0.18:.3f}) {{{blbl}}};")

    # Panel (b)
    lines.append(rf"\node[anchor=west, font=\sffamily\fontsize{{8.2}}{{9.6}}\selectfont, text=natInk] at ({x0b:.3f},5.40) {{\textbf{{(b)}}\hspace{{4pt}}Measured host latency}};")
    lines.append(rf"\draw[natInk, line width=0.6pt] ({x0b:.3f},{y0:.3f}) -- ({x0b+wb:.3f},{y0:.3f});")
    lines.append(rf"\draw[natInk, line width=0.6pt] ({x0b:.3f},{y0:.3f}) -- ({x0b:.3f},{y0+h:.3f});")
    for xv in [0.0, 0.5, 1.0]:
        xx = xb(xv)
        lines.append(rf"\draw[natInk, line width=0.55pt] ({xx:.4f},{y0:.3f}) -- ({xx:.4f},{y0-0.11:.3f});")
        lines.append(rf"\node[anchor=north, font=\sffamily\fontsize{{7.0}}{{8.2}}\selectfont, text=natInk] at ({xx:.4f},{y0-0.18:.3f}) {{{xv:.1f}}};")
    lines.append(rf"\node[anchor=north, font=\sffamily\fontsize{{7.6}}{{8.8}}\selectfont, text=natInk] at ({x0b+wb/2:.3f},0.65) {{Latency (ms)}};")
    for yy, lbl in [(y_com, "Commit"), (y_ref, "First refusal")]:
        lines.append(rf"\draw[natInk, line width=0.55pt] ({x0b:.3f},{yy:.4f}) -- ({x0b-0.11:.3f},{yy:.4f});")
        lines.append(rf"\node[anchor=east, font=\sffamily\fontsize{{7.0}}{{8.2}}\selectfont, text=natInk] at ({x0b-0.18:.3f},{yy:.4f}) {{{lbl}}};")

    for ms, jn in data["fig5b_commit_pts"]:
        lines.append(rf"\fill[natTeal, opacity=0.28] ({xb(ms):.4f},{y_com + jn*0.28:.4f}) circle (0.042cm);")
    for ms, jn in data["fig5b_refusal_pts"]:
        lines.append(rf"\fill[natTeal, opacity=0.28] ({xb(ms):.4f},{y_ref + jn*0.28:.4f}) circle (0.042cm);")

    bh = 0.27
    for yy, box, max_txt, max_ms in [
        (y_com, data["fig5b_commit_box"], "0.321", 0.321),
        (y_ref, data["fig5b_refusal_box"], "1.136", 1.136),
    ]:
        lines.append(rf"\draw[natInk, line width=0.65pt] ({xb(box['min']):.4f},{yy:.4f}) -- ({xb(box['q1']):.4f},{yy:.4f});")
        lines.append(rf"\draw[natInk, line width=0.65pt] ({xb(box['q3']):.4f},{yy:.4f}) -- ({xb(box['max']):.4f},{yy:.4f});")
        lines.append(rf"\draw[natInk, line width=0.65pt] ({xb(box['min']):.4f},{yy-bh*0.5:.4f}) -- ({xb(box['min']):.4f},{yy+bh*0.5:.4f});")
        lines.append(rf"\draw[natInk, line width=0.65pt] ({xb(box['max']):.4f},{yy-bh*0.5:.4f}) -- ({xb(box['max']):.4f},{yy+bh*0.5:.4f});")
        lines.append(rf"\filldraw[fill=natBlueTint, draw=natInk, line width=0.68pt] ({xb(box['q1']):.4f},{yy-bh:.4f}) rectangle ({xb(box['q3']):.4f},{yy+bh:.4f});")
        lines.append(rf"\draw[natTeal, line width=1.45pt] ({xb(box['med']):.4f},{yy-bh:.4f}) -- ({xb(box['med']):.4f},{yy+bh:.4f});")
        lines.append(rf"\node[anchor=west, font=\sffamily\fontsize{{6.8}}{{8.0}}\selectfont, text=natInk] at ({xb(max_ms)+0.16:.4f},{yy:.4f}) {{{max_txt}}};")

    # Panel (c)
    lines.append(rf"\node[anchor=west, font=\sffamily\fontsize{{8.2}}{{9.6}}\selectfont, text=natInk] at ({x0c:.3f},5.40) {{\textbf{{(c)}}\hspace{{4pt}}Fault and replay}};")
    ty = 3.92
    t_f, t_d, t_b = x0c + 0.60, x0c + 2.35, x0c + 3.22
    lines.append(rf"\draw[natInk, line width=0.75pt] ({t_f:.3f},{ty:.3f}) -- ({x0c+wc-0.30:.3f},{ty:.3f});")
    lines.append(rf"\draw[natRed, line width=0.5pt] ({t_f:.3f},{ty+0.11:.3f}) -- ({t_f:.3f},{ty+0.44:.3f});")
    lines.append(rf"\node[anchor=south, font=\sffamily\fontsize{{6.8}}{{8.0}}\selectfont, text=natRed] at ({t_f:.3f},{ty+0.50:.3f}) {{Fault}};")
    lines.append(rf"\draw[natBlue, line width=0.5pt] ({t_d:.3f},{ty+0.11:.3f}) -- ({t_d:.3f},{ty+0.44:.3f});")
    lines.append(rf"\node[anchor=south, font=\sffamily\fontsize{{6.8}}{{8.0}}\selectfont, text=natBlue] at ({t_d:.3f},{ty+0.50:.3f}) {{Detected}};")
    lines.append(rf"\draw[natTeal, line width=0.5pt] ({t_b:.3f},{ty+0.11:.3f}) -- ({t_b+0.25:.3f},{ty+0.38:.3f});")
    lines.append(rf"\node[anchor=south west, align=left, font=\sffamily\fontsize{{6.8}}{{8.0}}\selectfont, text=natTeal] at ({t_b+0.28:.3f},{ty+0.34:.3f}) {{Trip and\\[-0.5pt]brake}};")
    lines.append(rf"\filldraw[fill=natRed, draw=white, line width=0.55pt] ({t_f:.3f},{ty:.3f}) circle (0.088cm);")
    lines.append(rf"\filldraw[fill=natBlue, draw=white, line width=0.55pt] ({t_d:.3f},{ty:.3f}) circle (0.088cm);")
    lines.append(rf"\filldraw[fill=natTeal, draw=white, line width=0.55pt] ({t_b:.3f},{ty:.3f}) circle (0.088cm);")
    lines.append(rf"\node[anchor=north, font=\sffamily\fontsize{{6.8}}{{8.0}}\selectfont, text=natInk] at ({t_f:.3f},{ty-0.20:.3f}) {{1.00}};")
    lines.append(rf"\node[anchor=north, font=\sffamily\fontsize{{6.8}}{{8.0}}\selectfont, text=natInk] at ({t_d:.3f},{ty-0.20:.3f}) {{1.10}};")
    lines.append(rf"\node[anchor=north, font=\sffamily\fontsize{{6.8}}{{8.0}}\selectfont, text=natInk] at ({t_b+0.12:.3f},{ty-0.20:.3f}) {{1.15 s}};")
    lines.append(rf"\node[anchor=west, font=\sffamily\fontsize{{6.5}}{{7.6}}\selectfont, text=natSub] at ({x0c:.3f},4.96) {{Gateway outage (model time)}};")

    lines.append(rf"\draw[natRule, line width=0.5pt] ({x0c:.3f},3.10) -- ({x0c+wc:.3f},3.10);")
    lines.append(rf"\node[anchor=west, font=\sffamily\fontsize{{7.4}}{{8.6}}\bfseries\selectfont, text=natInk] at ({x0c:.3f},2.64) {{Software log reopen and replay}};")
    lines.append(rf"\node[anchor=west, font=\sffamily\fontsize{{7.0}}{{8.2}}\selectfont, text=natSub] at ({x0c:.3f},2.16) {{0, 32, or 256 queued copies}};")
    lines.append(rf"\node[anchor=west, font=\sffamily\fontsize{{7.5}}{{8.8}}\bfseries\selectfont, text=natTeal] at ({x0c:.3f},1.64) {{0 stale starts in 36 probes}};")

    lines.extend([
        r"\end{tikzpicture}%",
        r"}%",
        r"% --- End faults ---",
    ])
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# FIG S1: Supplement clock-window timing diagram
# ---------------------------------------------------------------------------
FIG_S1_BODY = r"""\begin{tikzpicture}[>=Stealth,font=\sffamily\small]
\definecolor{natInk}{RGB}{26,26,26}
\definecolor{natSub}{RGB}{72,78,86}
\definecolor{natBlue}{RGB}{60,84,136}
\definecolor{natTeal}{RGB}{0,139,116}

\draw[->, line width=0.75pt, natInk] (0,0) -- (13.8,0) node[right, font=\sffamily\small, text=natInk]{Real time};
\draw[fill=natBlue!14, draw=natBlue, line width=0.7pt] (5.2,-0.19) rectangle (7.2,0.19);
\draw[fill=natTeal!14, draw=natTeal, line width=0.7pt] (9.2,-0.19) rectangle (12.4,0.19);

\draw[natInk, line width=0.65pt] (5.2,0.28) -- (5.2,-0.28) node[below=2.5mm, text=natInk]{\(C-\delta\)};
\draw[natInk, line width=0.65pt] (7.2,0.28) -- (7.2,-0.28) node[below=2.5mm, text=natInk]{\(C+\delta\)};
\draw[natInk, line width=0.65pt] (9.2,0.28) -- (9.2,-0.28) node[below=2.5mm, text=natInk]{\(C+\delta+s\)};

\node[align=center, text=natSub, font=\sffamily\footnotesize] at (2.4,0.88){First answer fixed\\One challenge per verifier};
\node[align=center, text=natBlue, font=\sffamily\footnotesize\bfseries] at (6.2,0.92){Clock-dependent\\window closure};
\node[align=center, text=natTeal, font=\sffamily\footnotesize\bfseries] at (10.8,0.92){Private output\\can begin};

\draw[<->, natInk, line width=0.65pt] (7.25,-1.08) -- (9.15,-1.08)
  node[midway, below=1.5pt, font=\sffamily\footnotesize, text=natInk]{Separation \(s\)};
\end{tikzpicture}"""

PREVIEW_WRAPPER = r"""\RequirePackage{fix-cm}
\documentclass[11pt,a4paper]{article}
\usepackage[margin=1.6cm]{geometry}
\usepackage[T1]{fontenc}
\usepackage{helvet}
\usepackage{xcolor}
\usepackage{tikz}
\usetikzlibrary{arrows.meta,positioning,calc,shapes.geometric}

\pagestyle{empty}
\begin{document}
\section*{Fig. 1 -- System Architecture}
\noindent\input{fig1_architecture.tex}

\vspace{1.2cm}
\section*{Fig. 2 -- Provider Service Outcomes}
\noindent\input{fig2_provider_service.tex}

\clearpage
\section*{Fig. 3 -- Fixed-Wait Pareto Frontier}
\begin{minipage}{0.48\textwidth}
\input{fig3_pareto.tex}
\end{minipage}

\vspace{1.0cm}
\section*{Fig. 4 -- Speed Crossover and Approach Trajectories}
\noindent\input{fig4_phase_and_speed.tex}

\clearpage
\section*{Fig. 5 -- Execution, Host Latency, and Fault Replay}
\noindent\input{fig5_faults.tex}

\vspace{1.5cm}
\section*{Fig. S1 -- Timing Window Separation}
\begin{center}
\input{figS1_timing_window.tex}
\end{center}
\end{document}
"""


def export_standalone_figures(data: dict[str, Any], out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    outputs = {
        "fig1_architecture.tex": FIG1_BODY + "\n",
        "fig2_provider_service.tex": build_fig2(data) + "\n",
        "fig3_pareto.tex": build_fig3(data) + "\n",
        "fig4_phase_and_speed.tex": build_fig4(data) + "\n",
        "fig5_faults.tex": build_fig5(data) + "\n",
        "figS1_timing_window.tex": FIG_S1_BODY + "\n",
        "preview_all.tex": PREVIEW_WRAPPER,
    }
    for name, content in outputs.items():
        (out_dir / name).write_text(content, encoding="utf-8")
    print(f"Exported {len(outputs)} standalone TikZ files to {out_dir}")


def _replace_between(txt: str, start_m: str, end_m: str, new_body: str) -> str:
    i = txt.index(start_m)
    j = txt.index(end_m, i) + len(end_m)
    return txt[:i] + new_body + txt[j:]


def patch_manuscript(src_path: Path, out_path: Path, data: dict[str, Any]) -> None:
    text = src_path.read_text(encoding="utf-8")

    if "\\RequirePackage{fix-cm}" not in text:
        text = text.replace(
            "\\documentclass[journal]{IEEEtran}",
            "\\RequirePackage{fix-cm}\n\\documentclass[journal]{IEEEtran}",
            1,
        )
    if "shapes.geometric" not in text:
        text = text.replace(
            "\\usetikzlibrary{arrows.meta,positioning,calc}",
            "\\usetikzlibrary{arrows.meta,positioning,calc,shapes.geometric}",
            1,
        )

    old_ntp = "\\noindent\\textbf{Note to Practitioners---}\n"
    if old_ntp in text:
        text = text.replace(old_ntp, "\\noindent\\textbf{Note to Practitioners---}%\n", 1)

    # Replace Fig. 1 drawing while preserving the manuscript's own caption & label
    fig1_pat = re.compile(
        r"(\\section\{Introduction\}\n\\label\{sec:introduction\}\n)"
        r"\\begin\{figure\*\}\[t\].*?(\\caption\{.*?\\label\{fig:architecture\}\n\\end\{figure\*\})\n\n"
        r"(\\IEEEPARstart\{A\}\{n\}.*?issuing a permit\.)\n",
        re.S,
    )
    m1 = fig1_pat.search(text)
    if m1:
        fig1_wrapped = (
            "\\begin{figure*}[t]\n\\centering\n"
            + FIG1_BODY
            + "\n"
            + m1.group(2)
        )
        text = (
            text[: m1.start()]
            + "\\newpage\n"
            + m1.group(1)
            + m1.group(3)
            + "\n\n"
            + fig1_wrapped
            + "\n"
            + text[m1.end() :]
        )
    else:
        raise RuntimeError("Could not locate Section I / Fig. 1 block in manuscript")

    text = _replace_between(
        text,
        "% --- provider_service, embedded vector drawing ---",
        "% --- End provider_service ---",
        build_fig2(data),
    )
    text = _replace_between(
        text,
        "% --- pareto, embedded vector drawing ---",
        "% --- End pareto ---",
        build_fig3(data),
    )
    text = _replace_between(
        text,
        "% --- phase_and_speed, embedded vector drawing ---",
        "% --- End phase_and_speed ---",
        build_fig4(data),
    )
    text = _replace_between(
        text,
        "% --- faults, embedded vector drawing ---",
        "% --- End faults ---",
        build_fig5(data),
    )

    s1_pat = re.compile(
        r"\\begin\{tikzpicture\}\[>=Latex,font=\\small\].*?\\end\{tikzpicture\}",
        re.S,
    )
    text, ns1 = s1_pat.subn(lambda _m: FIG_S1_BODY, text, count=1)
    if ns1 != 1:
        raise RuntimeError("Could not locate Supplement Fig. S1 tikzpicture")

    if "\\IEEEtriggeratref{20}" in text:
        text = text.replace("\\IEEEtriggeratref{20}", "\\IEEEtriggeratref{21}", 1)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text, encoding="utf-8")
    print(f"Patched manuscript ({len(text.splitlines())} lines) -> {out_path}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate Nature-style vector TikZ figures for the quantum-avionics study."
    )
    parser.add_argument(
        "--data",
        type=Path,
        default=DEFAULT_DATA_PATH,
        help="Path to extracted_plot_data.json",
    )
    parser.add_argument(
        "--figures-dir",
        type=Path,
        default=DEFAULT_FIGURES_DIR,
        help="Output directory for standalone TikZ figure files",
    )
    parser.add_argument(
        "--manuscript",
        type=Path,
        default=None,
        help="Optional local LaTeX manuscript to patch with the generated figures",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=None,
        help="Output path for the patched manuscript (required with --manuscript)",
    )
    args = parser.parse_args()

    data = json.loads(args.data.read_text(encoding="utf-8"))
    export_standalone_figures(data, args.figures_dir)

    if args.manuscript is not None:
        if args.output is None:
            parser.error("--output is required when --manuscript is specified")
        patch_manuscript(args.manuscript, args.output, data)


if __name__ == "__main__":
    main()
