"""Render the profile's SVGs with the Python standard library."""

import argparse
import json
from pathlib import Path
from xml.sax.saxutils import escape


ROOT = Path(__file__).resolve().parent.parent
ART = ROOT / "assets"
WORDMARK = json.loads((ROOT / "scripts/wordmark.json").read_text(encoding="utf-8"))

# Palette roles shared by the cover and project figures. The SVG follows the
# color scheme of its embedding page, including GitHub's forced theme.
PALETTES = {
    "light": {
        "paper": "#f7f3eb", "field": "#eee8dc", "line": "#d7cebd",
        "grid": "#aa9e8a", "ink": "#20241f", "muted": "#635b50",
        "accent": "#a32d20", "signal": "#bd3b28", "wash": "#f1d9cf",
        "face": "#f4ede0", "edge": "#dcd0bc", "structure": "#857966",
    },
    "dark": {
        "paper": "#1a1b1a", "field": "#242420", "line": "#434138",
        "grid": "#686457", "ink": "#f2eadc", "muted": "#bfb4a4",
        "accent": "#ffa18b", "signal": "#f9886d", "wash": "#452b26",
        "face": "#333128", "edge": "#26241e", "structure": "#948773",
    },
}

DRAWING_PATTERNS = '''<defs>
  <pattern id="dots" width="16" height="16" patternUnits="userSpaceOnUse">
    <circle cx="8" cy="8" r=".8" fill="var(--grid)" opacity=".45"/>
  </pattern>
  <pattern id="hatch" width="5" height="5" patternUnits="userSpaceOnUse">
    <path d="M0 5 5 0" stroke="var(--grid)" stroke-width=".65"/>
  </pattern>
</defs>'''


def css(palette):
    return "".join(f"--{role}:{color};" for role, color in PALETTES[palette].items())


def canvas(width, height, title, art):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
  <title>{escape(title)}</title>
  <style>
    :root{{{css("light")}}}
    @media (prefers-color-scheme: dark){{:root{{{css("dark")}}}}}
    .ink{{fill:var(--ink)}}
    .mono{{font-family:ui-monospace, 'SFMono-Regular', Consolas, 'Liberation Mono', monospace}}
    .sans{{font-family:system-ui, 'Segoe UI', sans-serif;font-weight:600}}
  </style>
  <defs>
    <clipPath id="frame"><rect width="{width}" height="{height}" rx="7"/></clipPath>
  </defs>
  <g clip-path="url(#frame)">
    <rect width="{width}" height="{height}" fill="var(--paper)"/>
{art}
  </g>
  <rect x=".5" y=".5" width="{width - 1}" height="{height - 1}" rx="7" fill="none" stroke="var(--line)"/>
</svg>
'''


def label(x, y, name, size, *, kind="sans", anchor="middle"):
    return (f'<text class="ink {kind}" x="{x}" y="{y}" text-anchor="{anchor}" '
            f'font-size="{size}">{escape(name)}</text>')


def mark(x, y, scale):
    return f'''<g transform="translate({x} {y}) scale({scale})" fill="none" stroke="var(--signal)" stroke-linecap="square">
      <path d="M.5.5H31.5V31.5H.5z"/>
      <path d="M7 7v18M7 16h12M19 7v18m0-9 6-9m-6 9 6 9" stroke-width="1.7"/>
    </g>'''


def registration(x, y):
    return f'<path d="M{x - 4} {y}h8m-4-4v8" fill="none" stroke="var(--grid)" stroke-width="1"/>'


def point(x, y, along, across):
    """Project a point from a plate's unit grid to its isometric face."""
    return x + 162 * along + 186 * across, y - 54 * along + 62 * across


def coord(p):
    return f"{p[0]:.2f},{p[1]:.2f}"


def poly(points, fill, stroke="structure"):
    values = " ".join(coord(p) for p in points)
    return f'<polygon points="{values}" fill="{fill}" stroke="var(--{stroke})" stroke-width="1"/>'


def plate(x, y):
    origin, far, right, near = [point(x, y, a, b) for a, b in ((0, 0), (1, 0), (1, 1), (0, 1))]
    thickness = 8
    down = [(i, j + thickness) for i, j in (origin, near, right)]
    left_edge = poly((origin, near, down[1], down[0]), "var(--edge)")
    right_edge = poly((near, right, down[2], down[1]), "var(--edge)")
    face = poly((origin, far, right, near), "var(--face)")
    grid = []
    for tick in (.125, .25, .375, .5, .625, .75, .875):
        grid.append(f'M{coord(point(x, y, tick, 0))}L{coord(point(x, y, tick, 1))}')
        grid.append(f'M{coord(point(x, y, 0, tick))}L{coord(point(x, y, 1, tick))}')
    area = poly([point(x, y, a, b) for a, b in ((.75, .75), (1, .75), (1, 1), (.75, 1))], "url(#hatch)", "grid")
    return f'''<g>{left_edge}{right_edge}{face}
      <path d="{' '.join(grid)}" fill="none" stroke="var(--grid)" stroke-width=".65" opacity=".66"/>
      {area}</g>'''


def section_drawing():
    x = 0
    heights = (57, 114, 171)
    layers = "\n".join(plate(x, y) for y in reversed(heights))
    guides = []
    for a, b in ((0, 0), (1, 0), (1, 1), (0, 1)):
        start, end = point(x, heights[0], a, b), point(x, heights[-1], a, b)
        guides.append(f'M{coord(start)}L{coord(end)}')
    segments = (
        ((.72, .27), (.72, .67), (.50, .67)),
        ((.50, .67), (.50, .42), (.30, .42)),
        ((.30, .42), (.30, .19), (.43, .19)),
    )
    path = [point(x, y, a, b) for y, row in zip(heights, segments) for a, b in row]
    wire = "M" + "L".join(map(coord, path))
    contacts = "".join(f'<circle cx="{a:.2f}" cy="{b:.2f}" r="4.5" fill="var(--paper)" stroke="var(--signal)" stroke-width="2.2"/>'
                       for a, b in (path[0], path[2], path[5], path[-1]))
    return f'''{layers}
    <path d="{' '.join(guides)}" fill="none" stroke="var(--structure)" stroke-width=".9" stroke-dasharray="2 5"/>
    <path d="{wire}" fill="none" stroke="var(--paper)" stroke-width="5" stroke-linejoin="round"/>
    <path d="{wire}" fill="none" stroke="var(--signal)" stroke-width="2.3" stroke-linejoin="round"/>
    {contacts}'''


def word(name, x, y, size):
    scale = size / 1000
    return f'<path class="ink" d="{WORDMARK[name]}" transform="translate({x} {y}) scale({scale} {-scale})"/>'


def hero(compact):
    drawing = section_drawing()
    if compact:
        art = f'''{DRAWING_PATTERNS}
    <rect x="0" y="292" width="600" height="168" fill="var(--field)"/>
    <rect x="0" y="292" width="600" height="168" fill="url(#dots)"/>
    <path d="M28 83h544M0 292h600M28 432h544" fill="none" stroke="var(--line)"/>
    {mark(30, 28, 1.12)}
    {label(82, 53, '@himasudo', 23, kind='mono', anchor='start')}
    {word('Himanshu', 28, 171, 118)}
    {word('Kandpal', 28, 265, 118)}
    <g transform="translate(174 299) scale(.72 .54)">{drawing}</g>
    {registration(31, 321)}{registration(567, 321)}{registration(31, 406)}{registration(567, 406)}'''
        return canvas(600, 460, "Himanshu Kandpal", art)

    art = f'''{DRAWING_PATTERNS}
    <rect x="491" y="0" width="469" height="348" fill="var(--field)"/>
    <rect x="491" y="0" width="469" height="348" fill="url(#dots)"/>
    <path d="M32 74h896M32 311h896M491 0v348" fill="none" stroke="var(--line)"/>
    {mark(43, 24, 1)}
    {label(89, 44, '@himasudo', 15, kind='mono', anchor='start')}
    {word('Himanshu', 42, 175, 119)}
    {word('Kandpal', 42, 268, 119)}
    <g transform="translate(547 89) scale(1.035 .91)">{drawing}</g>
    {registration(514, 74)}{registration(926, 74)}{registration(514, 311)}{registration(926, 311)}'''
    return canvas(960, 348, "Himanshu Kandpal", art)


# Project-specific line symbols in a 48 × 48 view. Their labels are plain SVG
# text, with the same project facts also present in the README's native text.
SYMBOLS = {
    "plan": '<path d="M6 10h21M6 24h36M6 38h28M33 10h9M40 38h2"/><circle cx="28" cy="10" r="2.5"/>',
    "run": '<path d="M11 6H6v36h5m26-36h5v36h-5M19 14l-9 10 9 10m10-20 9 10-9 10"/>',
    "verify": '<path d="M24 3 43 12v17L24 45 5 29V12z"/><path d="m15 24 6 6 12-13" stroke-width="3"/>',
    "pr": '<path d="M13 12v23m21 0V25c0-7-5-12-12-12m0 0 6-6m-6 6 6 6"/><circle cx="13" cy="8" r="4"/><circle cx="13" cy="40" r="4"/><circle cx="34" cy="40" r="4"/>',
    "wal": '<path d="M12 3h18l8 8v33H12zM30 3v9h8M18 20h14m-14 8h14m-14 8h9M7 10v34"/>',
    "sync": '<path d="M24 4v21m-6-6 6 6 6-6M5 29h38v13H5zM10 35h3m4 0h3m16 0h2"/>',
    "apply": '<path d="M6 7h36v34H6zM6 18h36M6 29h36M18 7v34m12-34v34"/><path d="M21 21h6v5h-6z" fill="var(--signal)"/>',
    "reply": '<path d="M6 15h29M28 8l7 7-7 7M42 34H13m7-7-7 7 7 7"/>',
}


def symbol(key, x, y, scale, color):
    return (f'<g transform="translate({x - 24 * scale:.2f} {y - 24 * scale:.2f}) scale({scale})" '
            f'fill="none" stroke="var(--{color})" stroke-width="1.8" stroke-linecap="round" '
            f'stroke-linejoin="round">{SYMBOLS[key]}</g>')


def project(kind, compact):
    width, height = (600, 154) if compact else (960, 153)
    area_top, track_y = (10, 125) if compact else (12, 122)
    stages, title = {
        "loopn": ((('Plan', 'plan'), ('Run', 'run'), ('Verify', 'verify'), (('Open PR' if compact else 'Pull request'), 'pr')),
                  'Loopn workflow'),
        "kvstore": ((('WAL', 'wal'), ('fsync', 'sync'), ('Apply', 'apply'), ('Reply', 'reply')),
                    'kvstore durable write order'),
    }[kind]
    n = len(stages)
    gap = width / n
    positions = [round((i + .5) * gap, 2) for i in range(n)]
    emphasis = {2} if kind == "loopn" else {0, 1}
    active_x = min(emphasis) * gap
    active_width = len(emphasis) * gap
    inset = 12
    blocks = [f'<rect x="{active_x + inset}" y="{area_top}" width="{active_width - inset * 2}" height="{height - area_top * 2}" rx="3" fill="var(--wash)"/>']
    blocks.append(f'<path d="M24 {track_y}H{width - 24}" stroke="var(--structure)" stroke-width="1" fill="none"/>')
    if kind == "kvstore":
        blocks.append(f'<path d="M{positions[0]} {track_y}H{positions[1]}" stroke="var(--signal)" stroke-width="2"/>')
    for i, (name, key) in enumerate(stages):
        x = positions[i]
        is_focus = i in emphasis
        color = "accent" if is_focus else "muted"
        blocks.append(symbol(key, x, 49, 1 if compact else 1.04, color))
        blocks.append(label(x, 94, name, 28 if compact else 20))
        blocks.append(f'<circle cx="{x}" cy="{track_y}" r="{4.8 if is_focus else 3.5}" '
                      f'fill="var(--{"signal" if is_focus else "paper"})" stroke="var(--{color})" stroke-width="1.5"/>')
        if i < n - 1:
            arrow = (i + 1) * gap
            blocks.append(f'<path d="m{arrow - 4} {track_y - 4} 4 4-4 4" fill="none" stroke="var(--structure)" stroke-width="1.25"/>')
    return canvas(width, height, title, "\n    ".join(blocks))


def memory(compact):
    width, height = (600, 163) if compact else (960, 172)
    src, cache, dram = (100, 300, 500) if compact else (167, 480, 793)
    center_y = 69 if compact else 73
    cell = 18 if compact else 23
    cache_left = cache - 3 * cell
    cache_right = cache + 3 * cell
    cache_top = center_y - 27
    expression = 'data[i]' if compact else 'hist[data[i]]++'
    size = 27 if compact else 21
    chips = []
    for i in range(4):
        x = dram - 48 + 25 * i
        chips.append(f'<rect x="{x}" y="{center_y - 13}" width="20" height="26" rx="1" fill="var(--face)" stroke="var(--muted)"/>')
        chips.append(f'<path d="M{x + 6} {center_y - 17}v4m8-4v4m-8 26v4m8-4v4" stroke="var(--structure)" fill="none"/>')
    grid = ''.join(f'<path d="M{cache_left + i * cell} {cache_top}v54"/>' for i in range(1, 6))
    link_start = src + (71 if compact else 114)
    link_y = center_y + 1
    dram_in = dram - 62
    art = f'''<path d="M{width - width // 3} 0H{width}V{height}H{width - width // 3}z" fill="var(--field)"/>
    <path d="M{link_start} {link_y}H{cache_left - 10}" stroke="var(--structure)" fill="none"/>
    <path d="M{cache_right} {link_y}H{dram_in}m-5-4 5 4-5 4" stroke="var(--signal)" stroke-width="1.6" fill="none"/>
    <rect x="{cache_left - 4}" y="{cache_top - 4}" width="{cell * 6 + 8}" height="62" fill="var(--field)" stroke="var(--line)" rx="3"/>
    <rect x="{cache_left}" y="{cache_top + 18}" width="{cell * 6}" height="18" fill="var(--wash)"/>
    <g stroke="var(--structure)" stroke-width=".9" fill="none">
      <rect x="{cache_left}" y="{cache_top}" width="{cell * 6}" height="54"/>
      <path d="M{cache_left} {cache_top + 18}H{cache_right}m-{cell * 6} 18h{cell * 6}"/>
      {grid}
    </g>
    <rect x="{cache_left + 3 * cell + 2}" y="{cache_top + 20}" width="{cell - 4}" height="14" fill="var(--paper)" stroke="var(--signal)" stroke-width="1.4" stroke-dasharray="2 1"/>
    <path d="M{dram - 58} {center_y - 22}h116v40h-37l-4 5h-15l-4-5h-56z" fill="var(--field)" stroke="var(--muted)" stroke-width="1.2"/>
    {''.join(chips)}
    {label(src, center_y + 7, expression, size, kind='mono')}
    {label(src, height - 27, 'C source', size)}
    {label(cache, height - 27, 'CPU cache', size)}
    {label(dram, height - 27, 'DRAM', size)}'''
    if not compact:
        art += label((cache_right + dram_in) / 2, link_y - 9, 'on miss', 14, kind='mono')
    return canvas(width, height, 'A memory access on a cache miss', art)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Confirm that committed SVGs match the source.")
    options = parser.parse_args()
    assets = {"hero/cover.svg": hero(False), "hero/cover-compact.svg": hero(True)}
    for name in ("loopn", "kvstore"):
        assets[f"projects/{name}.svg"] = project(name, False)
        assets[f"projects/{name}-compact.svg"] = project(name, True)
    assets["projects/memory.svg"] = memory(False)
    assets["projects/memory-compact.svg"] = memory(True)
    stale = []
    for name, data in assets.items():
        path = ART / name
        if options.check:
            if not path.is_file() or path.read_text(encoding="utf-8") != data:
                stale.append(name)
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(data, encoding="utf-8")
    if stale:
        parser.exit(1, "Regenerate these assets with python3 scripts/render_art.py: " + ", ".join(stale) + "\n")


if __name__ == "__main__":
    main()
