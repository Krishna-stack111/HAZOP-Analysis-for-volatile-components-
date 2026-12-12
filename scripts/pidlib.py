"""Minimal ISA-style SVG symbol library used to draw the PFD and P&IDs (pure Python, no deps)."""
import re
FONT = "Arial, Helvetica, sans-serif"
INK = "#1b2a3a"

LINE_STYLES = {
    "process": (INK, 2.4, None),
    "ethanol": ("#b5451b", 2.4, None),
    "steam": ("#c0392b", 2.0, "8 3"),
    "water": ("#1f6fb2", 2.0, None),
    "n2": ("#2e8b57", 2.0, "10 3 2 3"),
    "vent": ("#7f8c8d", 1.8, "6 3"),
    "signal": ("#1f6fb2", 1.1, "4 3"),
    "solid": ("#6b4e16", 2.8, None),
}



LIGHT_FILLS = {"#eef4fa","#fdf1e7","#f3f9f3","#f5f1e6","#f9efe0","#fdf2f0","#fbfbfb","#fffdf4","#fff8f6","#f1f5f9","#fdeaea","#fff4dc","#f4f6f8"}
BRIGHT = {"#c0392b":"#ff8f84","#2e8b57":"#6fe3a0","#1f6fb2":"#5ec8ff","#b5451b":"#ffa14a","#7f8c8d":"#b4c3d4","#6b4e16":"#e8b84a",
          "#555":"#c3d8f5","#555555":"#c3d8f5","#444":"#d5e5fa","#333":"#e9f1ff","#888":"#9db8dc","#e67e22":"#ffb066","#8e6b2f":"#e0b86a",
          "#16a085":"#4fe0c4","#d35400":"#ff9a52","#2980b9":"#6cc0ff","#7d3c98":"#c58be8","#8e44ad":"#c58be8","#ffe9b0":"#ffd37a",
          "#d0d5da":"#3d7ccb","#bbb":"#3d7ccb","#9aa9b8":"#8fb8e8","#95a5a6":"#b4c3d4","#8e6b2f ":"#e0b86a"}
BG = "#06306b"

def blueprint_el(el):
    tag = el[1:].split(" ")[0].split(">")[0]
    def rep(m):
        attr, val = m.group(1), m.group(2).lower()
        if val in ("#1b2a3a",):
            if attr == "fill":
                return 'fill="%s"' % ("#ffffff" if tag in ("text", "path", "polygon", "circle") else "#1e78d0")
            return 'stroke="#ffffff"'
        if val in ("#fff", "#ffffff"):
            if attr == "fill":
                return 'fill="%s"' % ("#ffffff" if tag == "text" else "#0b4f9e")
            return 'stroke="#ffffff"'
        if val in LIGHT_FILLS:
            return '%s="%s"' % (attr, "#0d5db0" if attr == "fill" else "#3d7ccb")
        if val in BRIGHT:
            return '%s="%s"' % (attr, BRIGHT[val])
        return m.group(0)
    return re.sub(r'(fill|stroke)="(#[0-9a-fA-F]{3,6})"', rep, el)

GRID = ('<defs><pattern id="g1" width="20" height="20" patternUnits="userSpaceOnUse"><path d="M20 0 L0 0 0 20" fill="none" stroke="#ffffff" stroke-opacity="0.07" stroke-width="0.6"/></pattern>'
        '<pattern id="g2" width="100" height="100" patternUnits="userSpaceOnUse"><path d="M100 0 L0 0 0 100" fill="none" stroke="#ffffff" stroke-opacity="0.16" stroke-width="0.9"/></pattern></defs>')


class Sheet:
    def __init__(self, w=1600, h=1000, title="", drawing_no="", rev="A", subtitle=""):
        self.w, self.h = w, h
        self.el = []
        self.defs = (
            '<defs><marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
            'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="%s"/></marker>'
            '<marker id="arrs" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" '
            'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#1f6fb2"/></marker></defs>' % INK
        )
        self.title, self.dno, self.rev, self.subtitle = title, drawing_no, rev, subtitle

    def add(self, s):
        self.el.append(s)

    def text(self, x, y, t, size=11, anchor="middle", weight="normal", fill=INK, italic=False):
        style = ' font-style="italic"' if italic else ""
        for i, ln in enumerate(str(t).split("\n")):
            ln = ln.replace("&", "&amp;").replace("<", "&lt;")
            self.add(
                f'<text x="{x}" y="{y + i * (size + 2)}" font-family="{FONT}" font-size="{size}" '
                f'text-anchor="{anchor}" font-weight="{weight}" fill="{fill}"{style}>{ln}</text>'
            )

    def rect(self, x, y, w, h, fill="none", stroke=INK, sw=1.5, rx=0, dash=None, op=1):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" '
            f'stroke-width="{sw}"{d} opacity="{op}"/>'
        )

    def line(self, pts, kind="process", arrow=True, label=None, lpos=None, color=None):
        c0, sw, dash = LINE_STYLES[kind]
        c = color or c0
        p = " ".join(f"{x},{y}" for x, y in pts)
        d = f' stroke-dasharray="{dash}"' if dash else ""
        if arrow:
            mk = ' marker-end="url(#arrs)"' if kind == "signal" else ' marker-end="url(#arr)"'
        else:
            mk = ""
        self.add(f'<polyline points="{p}" fill="none" stroke="{c}" stroke-width="{sw}"{d}{mk}/>')
        if label:
            x, y = lpos if lpos else ((pts[0][0] + pts[-1][0]) / 2, (pts[0][1] + pts[-1][1]) / 2 - 6)
            self.text(x, y, label, 9, fill=c)

    # ---- equipment -------------------------------------------------------
    def vessel(self, x, y, w, h, tag, name="", fill="#eef4fa", jacket=False, agitator=False):
        r = w / 2
        hh = min(14, h / 6)
        path = (
            f"M{x},{y+hh} Q{x},{y} {x+r},{y} Q{x+w},{y} {x+w},{y+hh} L{x+w},{y+h-hh} "
            f"Q{x+w},{y+h} {x+r},{y+h} Q{x},{y+h} {x},{y+h-hh} Z"
        )
        self.add(f'<path d="{path}" fill="{fill}" stroke="{INK}" stroke-width="2"/>')
        if jacket:
            self.add(
                f'<path d="M{x-6},{y+h*0.35} L{x-6},{y+h-hh-4} Q{x-6},{y+h+3} {x+r},{y+h+3} '
                f'Q{x+w+6},{y+h+3} {x+w+6},{y+h-hh-4} L{x+w+6},{y+h*0.35}" fill="none" stroke="#c0392b" stroke-width="1.6"/>'
            )
        if agitator:
            self.add(f'<line x1="{x+r}" y1="{y-16}" x2="{x+r}" y2="{y+h-22}" stroke="{INK}" stroke-width="2"/>')
            self.add(f'<line x1="{x+r-16}" y1="{y+h-22}" x2="{x+r+16}" y2="{y+h-22}" stroke="{INK}" stroke-width="3"/>')
            self.add(f'<circle cx="{x+r}" cy="{y-24}" r="8" fill="#fff" stroke="{INK}" stroke-width="1.6"/>')
            self.text(x + r, y - 21, "M", 9, weight="bold")
        self.text(x + r, y + h / 2 - 2, tag, 12, weight="bold")
        if name:
            self.text(x + r, y + h / 2 + 12, name, 9.5)

    def htank(self, x, y, w, h, tag, name="", fill="#fdf1e7"):
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2.4}" fill="{fill}" stroke="{INK}" stroke-width="2"/>')
        self.text(x + w / 2, y + h / 2 - 1, tag, 12, weight="bold")
        if name:
            self.text(x + w / 2, y + h / 2 + 12, name, 9.5)

    def pump(self, x, y, tag, r=17, kind="centrifugal"):
        self.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="2"/>')
        if kind == "diaphragm":
            self.add(f'<path d="M{x-r*0.7},{y} Q{x},{y-r*0.9} {x+r*0.7},{y}" fill="none" stroke="{INK}" stroke-width="1.8"/>')
        else:
            self.add(f'<path d="M{x-r*0.55},{y-r*0.85} L{x+r*0.95},{y} L{x-r*0.55},{y+r*0.85}" fill="none" stroke="{INK}" stroke-width="1.8"/>')
        self.text(x, y + r + 13, tag, 10.5, weight="bold")

    def hx(self, x, y, tag, name="", w=70, h=30, fill="#f3f9f3"):
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="{fill}" stroke="{INK}" stroke-width="2"/>')
        self.add(
            f'<path d="M{x+10},{y+h*0.7} L{x+w*0.3},{y+h*0.3} L{x+w*0.5},{y+h*0.7} L{x+w*0.7},{y+h*0.3} L{x+w-10},{y+h*0.7}" '
            f'fill="none" stroke="{INK}" stroke-width="1.5"/>'
        )
        self.text(x + w / 2, y + h + 13, tag, 10.5, weight="bold")
        if name:
            self.text(x + w / 2, y + h + 25, name, 9)

    def column(self, x, y, w, h, tag, name=""):
        self.vessel(x, y, w, h, tag, name, fill="#eef4fa")
        for i in range(1, 6):
            yy = y + h * 0.18 + i * (h * 0.6 / 6)
            self.add(f'<line x1="{x+4}" y1="{yy}" x2="{x+w-4}" y2="{yy}" stroke="#9aa9b8" stroke-width="1" stroke-dasharray="3 2"/>')

    def box(self, x, y, w, h, tag, name="", fill="#f5f1e6"):
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{fill}" stroke="{INK}" stroke-width="2"/>')
        self.text(x + w / 2, y + h / 2 - 2, tag, 12, weight="bold")
        if name:
            self.text(x + w / 2, y + h / 2 + 12, name, 9.5)

    # ---- valves & in-line items ------------------------------------------
    def valve(self, x, y, tag="", rot=0, kind="gate", fail=None, size=9):
        s = size
        if kind == "check":
            self.add(
                f'<g transform="rotate({rot} {x} {y})"><path d="M{x-s},{y-s} L{x+s},{y} L{x-s},{y+s} Z" fill="#fff" '
                f'stroke="{INK}" stroke-width="1.8"/><line x1="{x+s}" y1="{y-s}" x2="{x+s}" y2="{y+s}" stroke="{INK}" stroke-width="2"/></g>'
            )
        else:
            fillc = "#ffe9b0" if kind in ("xv", "control") else "#fff"
            self.add(
                f'<g transform="rotate({rot} {x} {y})"><path d="M{x-s},{y-s*0.8} L{x+s},{y+s*0.8} L{x+s},{y-s*0.8} L{x-s},{y+s*0.8} Z" '
                f'fill="{fillc}" stroke="{INK}" stroke-width="1.8"/></g>'
            )
            if kind in ("control", "xv"):
                self.add(
                    f'<path d="M{x-s*0.7},{y-s*0.9-14} Q{x},{y-s*0.9-26} {x+s*0.7},{y-s*0.9-14} Z" fill="#fff" stroke="{INK}" stroke-width="1.5"/>'
                )
                self.add(f'<line x1="{x}" y1="{y-s*0.9}" x2="{x}" y2="{y-s*0.9-14}" stroke="{INK}" stroke-width="1.5"/>')
        if tag:
            self.text(x, y + s + 12, tag + (f"\n({fail})" if fail else ""), 8.8, weight="bold")

    def psv(self, x, y, tag, set_p="", up=True):
        d = -1 if up else 1
        self.add(f'<path d="M{x-8},{y} L{x+8},{y} L{x},{y+d*14} Z" fill="#fff" stroke="{INK}" stroke-width="1.8"/>')
        self.add(f'<path d="M{x},{y+d*14} L{x-8},{y+d*28} L{x+8},{y+d*28} Z" fill="#fff" stroke="{INK}" stroke-width="1.8"/>')
        self.text(x + 14, y + d * 10, tag + ("\n" + set_p if set_p else ""), 8.8, anchor="start", weight="bold")

    def inst(self, x, y, func, num, loc="field", r=15):
        """ISA bubble: loc = field | panel | sif (red square = safety instrumented function)"""
        self.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="1.6"/>')
        if loc in ("panel", "sif"):
            self.add(f'<line x1="{x-r}" y1="{y}" x2="{x+r}" y2="{y}" stroke="{INK}" stroke-width="1.2"/>')
        if loc == "sif":
            self.add(f'<rect x="{x-r-3}" y="{y-r-3}" width="{2*r+6}" height="{2*r+6}" fill="none" stroke="#c0392b" stroke-width="1.5"/>')
        if loc == "field":
            self.text(x, y + 3, func, 8.6, weight="bold")
            self.text(x, y + r + 11, num, 8.2)
        else:
            self.text(x, y - 2, func, 8.6, weight="bold")
            self.text(x, y + 10, num, 8.2)

    def tag_note(self, x, y, t, color="#c0392b"):
        self.text(x, y, t, 9, anchor="start", fill=color, weight="bold")

    def note(self, x, y, t, size=8.5, color="#555"):
        self.text(x, y, t, size, anchor="start", fill=color)

    def zone(self, x, y, w, h, label, color="#e67e22"):
        self.rect(x, y, w, h, fill=color, stroke=color, sw=1.5, rx=8, dash="10 5", op=0.07)
        self.rect(x, y, w, h, fill="none", stroke=color, sw=1.5, rx=8, dash="10 5")
        self.text(x + 8, y + 14, label, 9.5, anchor="start", fill=color, weight="bold")

    # ---- title block / legend --------------------------------------------
    def titleblock(self, notes=None):
        w, h = self.w, self.h
        bx, by, bw, bh = w - 520, h - 118, 505, 104
        self.rect(10, 10, w - 20, h - 20, stroke=INK, sw=2.5)
        self.rect(bx, by, bw, bh, fill="#fff", sw=1.8)
        self.add(f'<line x1="{bx}" y1="{by+34}" x2="{bx+bw}" y2="{by+34}" stroke="{INK}"/>')
        self.add(f'<line x1="{bx+350}" y1="{by+34}" x2="{bx+350}" y2="{by+bh}" stroke="{INK}"/>')
        self.text(bx + 8, by + 22, "RESVERATROL FROM GRAPE POMACE — 100 kg/day PILOT PLANT", 12.5, anchor="start", weight="bold")
        self.text(bx + 8, by + 54, self.title[:52], 11, anchor="start", weight="bold")
        self.text(bx + 8, by + 70, self.subtitle[:62], 9, anchor="start")
        self.text(bx + 8, by + 88, "Conceptual design for HAZOP — not for construction", 9, anchor="start", fill="#c0392b", weight="bold")
        self.text(bx + 358, by + 54, "Dwg: " + self.dno, 12, anchor="start", weight="bold")
        self.text(bx + 358, by + 72, "Rev: " + self.rev + "  (for HAZOP)", 10, anchor="start")
        self.text(bx + 358, by + 90, "Author: K. S. Malode", 10, anchor="start")
        lx, ly = 25, h - 112
        self.rect(lx, ly, 560, 96, fill="#fbfbfb", sw=1.2)
        self.text(lx + 8, ly + 15, "LEGEND", 10, anchor="start", weight="bold")
        items = [
            ("process", "Process (aqueous / slurry)"), ("ethanol", "Ethanol / ethanol–water (flammable)"),
            ("steam", "Steam / hot water"), ("water", "Cooling / chilled water"),
            ("n2", "Nitrogen"), ("vent", "Vent / relief"), ("signal", "Instrument signal"), ("solid", "Solids / powder"),
        ]
        for i, (k, t) in enumerate(items):
            cx = lx + 10 + (i % 2) * 275
            cy = ly + 32 + (i // 2) * 15
            self.line([(cx, cy), (cx + 40, cy)], kind=k, arrow=False)
            self.text(cx + 46, cy + 3, t, 9, anchor="start")
        if notes:
            nx = 600
            ny = h - 112
            self.rect(nx, ny, bx - nx - 12, 96, fill="#fffdf4", sw=1.2)
            self.text(nx + 8, ny + 15, "NOTES", 10, anchor="start", weight="bold")
            for i, n in enumerate(notes[:6]):
                self.text(nx + 8, ny + 30 + i * 11.5, n, 8.6, anchor="start")

    def save(self, path):
        defs = self.defs.replace("#1b2a3a", "#ffffff").replace("#1f6fb2", "#5ec8ff")
        head = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" viewBox="0 0 {self.w} {self.h}">'
                f'<rect width="100%" height="100%" fill="{BG}"/>' + GRID +
                f'<rect width="100%" height="100%" fill="url(#g1)"/><rect width="100%" height="100%" fill="url(#g2)"/>' + defs)
        body = "\n".join(blueprint_el(e) for e in self.el)
        with open(path, "w", encoding="utf-8") as f:
            f.write(head + body + "</svg>")
        try:
            import cairosvg
            cairosvg.svg2png(url=path, write_to=path.replace(".svg", ".png"), scale=1.5)
        except Exception as e:
            print("PNG export skipped:", e)
