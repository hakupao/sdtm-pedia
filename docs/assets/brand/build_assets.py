"""README hero banners + social preview for sdtm-pedia.

Run: python3 docs/assets/brand/build_assets.py   (stdlib only; PNG via headless Chrome or rsvg-convert)
Writes banner-{en,zh}-{light,dark}.svg and social-preview.{svg,png} next to this file.
Layout, tokens and helpers are copied from sdtm-rag docs/assets/brand/build_assets.py (scheme A);
only the copy and the right-hand card differ (an AE domain card instead of a Q&A card).
"""
from __future__ import annotations

import shutil
import subprocess
from pathlib import Path
from typing import Any
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent

THEMES = {
    "light": dict(bg="#ffffff", glow="#eef2ff", ink="#0f172a", ink2="#475569", ink3="#5b6b82",
                  line="#e2e8f0", panel="#ffffff", soft="#f6f7fb", user="#eef2ff",
                  accent="#4f46e5", accent2="#0891b2", chip="#eef2ff", chip_ink="#4338ca", ok="#059669"),
    "dark": dict(bg="#0b1120", glow="#1e2350", ink="#e5e7eb", ink2="#a3b0c2", ink3="#8a97ab",
                 line="#24304a", panel="#0f172a", soft="#111a2e", user="#1e2350",
                 accent="#818cf8", accent2="#22d3ee", chip="#1e2350", chip_ink="#c7d2fe", ok="#34d399"),
}

SANS = ("-apple-system, BlinkMacSystemFont, 'Segoe UI', 'PingFang SC', 'Hiragino Sans GB', "
        "'Microsoft YaHei', 'Noto Sans SC', 'Noto Sans CJK SC', Helvetica, Arial, sans-serif")
MONO = "ui-monospace, 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace"

COPY: dict[str, dict[str, Any]] = {
    "en": dict(
        eyebrow="CDISC SDTM · STRUCTURED KNOWLEDGE BASE",
        tag1="A multilingual knowledge base and", tag2_pre="", tag2_hl="source-grounded Q&A",
        tag2_post=" for CDISC SDTM.",
        chips=["63 domains", "1,005 codelists", "99.02% atom coverage", "Plain Markdown"],
        domain="AE — Adverse Events", cls="Events",
        rows=[("AETERM", "Reported Term for the Adverse Event", "", "Req"),
              ("AEDECOD", "Dictionary-Derived Term", "", "Req"),
              ("AESEV", "Severity/Intensity", "C66769", "Perm"),
              ("AESER", "Serious Event", "C66742", "Exp")],
    ),
    "zh": dict(
        eyebrow="CDISC SDTM · 结构化知识库",
        tag1="面向 CDISC SDTM 标准的", tag2_pre="多语言知识库与", tag2_hl="可溯源问答", tag2_post="",
        chips=["63 个域", "1,005 个码表", "原子级覆盖率 99.02%", "纯 Markdown"],
        domain="AE — Adverse Events", cls="Events",
        rows=[("AETERM", "Reported Term for the Adverse Event", "", "Req"),
              ("AEDECOD", "Dictionary-Derived Term", "", "Req"),
              ("AESEV", "Severity/Intensity", "C66769", "Perm"),
              ("AESER", "Serious Event", "C66742", "Exp")],
    ),
}

# Facts on the card come from knowledge_base/domains/AE/spec.md (Label / Controlled Terms / Core).
TABS = ["spec.md", "assumptions.md", "examples.md"]


def _t(x, y, text, *, size, fill, weight=400, family=SANS, anchor="start", ls=None, extra=""):
    ls_attr = f' letter-spacing="{ls}"' if ls is not None else ""
    return (f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}"{ls_attr}{extra}>{escape(text)}</text>')


def _chip_width(label: str, size: float) -> float:
    w = 0.0
    for ch in label:
        w += size * (1.0 if ord(ch) > 0x2E80 else 0.56)
    return w + 28


def _logo(x, y, s, gid):
    return (f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="{s * 0.25:.1f}" fill="url(#{gid})"/>'
            + _t(x + s / 2, y + s * 0.70, "S", size=s * 0.62, fill="#ffffff", weight=800, anchor="middle"))


def _card(x, y, w, c, lang, scale=1.0):
    """Domain card: the AE folder as the knowledge-base site shows it (spec.md tab, four variables)."""
    k = COPY[lang]
    s = scale
    h = 262 * s
    out = [f'<g filter="url(#shadow)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{16 * s}" '
           f'fill="{c["panel"]}" stroke="{c["line"]}"/></g>']
    for i in range(3):
        out.append(f'<circle cx="{x + (20 + i * 14) * s}" cy="{y + 20 * s}" r="{4 * s}" fill="{c["line"]}"/>')
    out.append(_t(x + 70 * s, y + 24.5 * s, "sdtm.bojiangz.com", size=12 * s, fill=c["ink3"]))
    out.append(f'<line x1="{x}" y1="{y + 40 * s}" x2="{x + w}" y2="{y + 40 * s}" stroke="{c["line"]}"/>')
    # domain title + class chip
    out.append(_t(x + 18 * s, y + 68 * s, k["domain"], size=15 * s, fill=c["ink"], weight=700))
    cw = _chip_width(k["cls"], 11 * s)
    out.append(f'<rect x="{x + w - 18 * s - cw}" y="{y + 54 * s}" width="{cw}" height="{20 * s}" rx="{10 * s}" '
               f'fill="{c["chip"]}"/>')
    out.append(_t(x + w - 18 * s - cw / 2, y + 68 * s, k["cls"], size=11 * s, fill=c["chip_ink"], weight=600,
                  anchor="middle"))
    # file tabs (spec.md active)
    tx = x + 18 * s
    for i, tab in enumerate(TABS):
        tw = len(tab) * 6.9 * s + 20 * s
        active = i == 0
        out.append(f'<rect x="{tx}" y="{y + 84 * s}" width="{tw}" height="{24 * s}" rx="{7 * s}" '
                   f'fill="{c["user"] if active else c["soft"]}" stroke="{c["accent"] if active else c["line"]}"'
                   f'/>')
        out.append(_t(tx + tw / 2, y + 100.5 * s, tab, size=11.5 * s, fill=c["accent"] if active else c["ink3"],
                      weight=700 if active else 500, family=MONO, anchor="middle"))
        tx += tw + 8 * s
    # variable rows
    for i, (var, label, code, core) in enumerate(k["rows"]):
        ry = y + (120 + i * 34) * s
        out.append(f'<rect x="{x + 18 * s}" y="{ry}" width="{w - 36 * s}" height="{28 * s}" rx="{7 * s}" '
                   f'fill="{c["soft"]}" stroke="{c["line"]}"/>')
        out.append(_t(x + 28 * s, ry + 18.5 * s, var, size=11.5 * s, fill=c["accent"], weight=700, family=MONO))
        out.append(_t(x + 98 * s, ry + 18.5 * s, label, size=11.5 * s, fill=c["ink2"]))
        bw = 38 * s
        bx = x + w - 26 * s - bw
        out.append(f'<rect x="{bx}" y="{ry + 6 * s}" width="{bw}" height="{16 * s}" rx="{4 * s}" fill="{c["chip"]}"/>')
        out.append(_t(bx + bw / 2, ry + 18 * s, core, size=10 * s, fill=c["chip_ink"], weight=700, anchor="middle"))
        if code:
            out.append(_t(bx - 8 * s, ry + 18.5 * s, code, size=11 * s, fill=c["ink3"], family=MONO, anchor="end"))
    return "".join(out)


def _defs(c, gid):
    return f"""<defs>
  <linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4f46e5"/><stop offset="1" stop-color="#06b6d4"/></linearGradient>
  <linearGradient id="hl" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{c['accent']}"/><stop offset="1" stop-color="{c['accent2']}"/></linearGradient>
  <radialGradient id="glow" cx="0.82" cy="0" r="0.75"><stop offset="0" stop-color="{c['glow']}"/><stop offset="1" stop-color="{c['bg']}" stop-opacity="0"/></radialGradient>
  <filter id="shadow" x="-20%" y="-20%" width="140%" height="160%"><feDropShadow dx="0" dy="14" stdDeviation="16" flood-color="#0f172a" flood-opacity="{0.16 if c['bg'] == '#ffffff' else 0.3}"/></filter>
</defs>"""


def _tagline_line2(x, y, k, c, size):
    # tspans keep one baseline; the highlighted run uses the brand gradient
    parts = []
    if k["tag2_pre"]:
        parts.append(f'<tspan fill="{c["ink"]}">{escape(k["tag2_pre"])}</tspan>')
    parts.append(f'<tspan fill="url(#hl)">{escape(k["tag2_hl"])}</tspan>')
    if k["tag2_post"]:
        parts.append(f'<tspan fill="{c["ink"]}">{escape(k["tag2_post"])}</tspan>')
    return (f'<text x="{x}" y="{y}" font-family="{SANS}" font-size="{size}" font-weight="700" '
            f'letter-spacing="-0.6">{"".join(parts)}</text>')


def banner(lang: str, theme: str) -> str:
    c, k = THEMES[theme], COPY[lang]
    W, H = 1280, 360
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" '
         f'aria-label="sdtm-pedia — {escape(k["tag1"] + (" " if k["tag1"].isascii() else "") + k["tag2_pre"] + k["tag2_hl"] + k["tag2_post"])}">',
         _defs(c, "brand"),
         f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="20" fill="{c["bg"]}" stroke="{c["line"]}"/>',
         f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="20" fill="url(#glow)"/>']
    X = 64
    o.append(_logo(X, 44, 48, "brand"))
    o.append(_t(X + 62, 77, "sdtm-pedia", size=30, fill=c["ink"], weight=800, ls=-0.5))
    o.append(_t(X, 136, k["eyebrow"], size=15, fill=c["accent"], weight=700, ls=1.4))
    o.append(_t(X, 188, k["tag1"], size=38, fill=c["ink"], weight=700, ls=-0.6))
    o.append(_tagline_line2(X, 236, k, c, 38))
    cx = X
    for label in k["chips"]:
        w = _chip_width(label, 15)
        o.append(f'<rect x="{cx}" y="274" width="{w:.1f}" height="38" rx="19" fill="{c["chip"]}"/>')
        o.append(_t(cx + w / 2, 298.5, label, size=15, fill=c["chip_ink"], weight=600, anchor="middle"))
        cx += w + 10
    o.append(_card(828, 48, 400, c, lang))
    o.append("</svg>")
    return "\n".join(o)


def social() -> str:
    c, k = THEMES["light"], COPY["en"]
    W, H = 1280, 640
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
         _defs(c, "brand"),
         f'<rect width="{W}" height="{H}" fill="{c["bg"]}"/>', f'<rect width="{W}" height="{H}" fill="url(#glow)"/>']
    X = 80
    o.append(_logo(X, 84, 56, "brand"))
    o.append(_t(X + 74, 124, "sdtm-pedia", size=34, fill=c["ink"], weight=800, ls=-0.6))
    o.append(_t(X, 222, k["eyebrow"], size=16, fill=c["accent"], weight=700, ls=2))
    o.append(_t(X, 290, "A multilingual", size=50, fill=c["ink"], weight=800, ls=-1))
    o.append(_t(X, 350, "knowledge base and", size=50, fill=c["ink"], weight=800, ls=-1))
    o.append(f'<text x="{X}" y="410" font-family="{SANS}" font-size="50" font-weight="800" letter-spacing="-1">'
             f'<tspan fill="url(#hl)">source-grounded Q&amp;A</tspan></text>')
    o.append(_t(X, 470, "for CDISC SDTM.", size=50, fill=c["ink"], weight=800, ls=-1))
    o.append(_t(X, 556, "sdtm.bojiangz.com  ·  github.com/hakupao/sdtm-pedia", size=18, fill=c["ink2"], weight=500))
    o.append(_card(700, 150, 500, c, "en", scale=1.18))
    o.append("</svg>")
    return "\n".join(o)


def main() -> None:
    for lang in COPY:
        for theme in THEMES:
            (OUT / f"banner-{lang}-{theme}.svg").write_text(banner(lang, theme), encoding="utf-8")
    svg = OUT / "social-preview.svg"
    svg.write_text(social(), encoding="utf-8")
    # Chrome renders the system UI font with real weights; rsvg-convert is the fallback.
    chrome = Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
    png = OUT / "social-preview.png"
    if chrome.exists():
        subprocess.run([str(chrome), "--headless=new", "--disable-gpu", "--hide-scrollbars",
                        "--window-size=1280,640", f"--screenshot={png}", svg.as_uri()],
                       check=True, capture_output=True)
    elif shutil.which("rsvg-convert"):
        subprocess.run(["rsvg-convert", "-w", "1280", "-h", "640", str(svg), "-o", str(png)], check=True)


if __name__ == "__main__":
    main()
