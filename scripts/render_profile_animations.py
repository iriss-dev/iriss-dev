"""Generate the profile's three animated, self-contained SVG images."""
from __future__ import annotations

from base64 import b64encode
from html import escape
from math import atan2, cos, hypot, pi, sin
from pathlib import Path
from random import Random

ASSETS = Path(__file__).resolve().parent.parent / "assets"
ROSE = "#f0a1ba"
TEXT = "#f7eaf0"
SOFT = "#beaebd"
MONO = "Consolas, 'Liberation Mono', monospace"
MOTION_CSS = """
.still { display: none; }
@media (prefers-reduced-motion: reduce) {
  .moving { display: none; }
  .still { display: inline; }
}
"""


def save(name: str, width: int, height: int, title: str, body: str) -> None:
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{escape(title)}">
<title>{escape(title)}</title>
<style>{MOTION_CSS}</style>
{body}
</svg>
'''
    (ASSETS / name).write_text(svg, encoding="utf-8")


def trace(points, count):
    points = list(points)
    lengths = [0.0]
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        lengths.append(lengths[-1] + hypot(x1 - x0, y1 - y0))
    index = 1
    for position in range(count):
        offset = lengths[-1] * position / count
        while lengths[index] < offset:
            index += 1
        x0, y0 = points[index - 1]
        x1, y1 = points[index]
        fraction = (offset - lengths[index - 1]) / (lengths[index] - lengths[index - 1])
        yield (x0 + (x1 - x0) * fraction, y0 + (y1 - y0) * fraction)


def ring(cx, cy, rx, ry, count):
    return [
        (cx + rx * cos(2 * pi * step / count), cy + ry * sin(2 * pi * step / count))
        for step in range(count)
    ]
def eclipse():
    return ring(0, 0, 112, 112, 145) + ring(0, 0, 125, 125, 62) + ring(0, 0, 103, 103, 55)


def cathedral():
    outline = [
        (-160, 122), (-160, 28), (-144, 28), (-144, -13), (-132, -31),
        (-118, -110), (-105, -31), (-92, -13), (-92, 42), (-67, 18),
        (-67, -26), (-48, -45), (-33, -69), (0, -153), (33, -69),
        (48, -45), (67, -26), (67, 18), (92, 42), (92, -13), (105, -31),
        (118, -110), (132, -31), (144, -13), (144, 28), (160, 28),
        (160, 122), (-160, 122),
    ]
    arch = [(-43, 120), (-43, 60), (-34, 42), (0, 12), (34, 42), (43, 60), (43, 120)]
    towers = [
        [(-132, 95), (-132, 19), (-118, -2), (-104, 19), (-104, 95)],
        [(104, 95), (104, 19), (118, -2), (132, 19), (132, 95)],
    ]
    return (
        list(trace(outline, 132)) + list(trace(arch, 38)) + ring(0, -26, 24, 24, 32)
        + list(trace(towers[0], 30)) + list(trace(towers[1], 30))
    )


def bolt():
    outline = [(-10, -123), (77, -123), (17, -24), (86, -24), (-45, 126),
               (-17, 33), (-87, 33), (-10, -123)]
    middle = [(x * .65, y * .65) for x, y in outline]
    inner = [(x * .32, y * .32) for x, y in outline]
    return list(trace(outline, 130)) + list(trace(middle, 86)) + list(trace(inner, 46))


def blossom():
    points = []
    for petal in range(5):
        rotation = petal * 2 * pi / 5 - pi / 2
        for x, y in ring(77, 0, 49, 29, 44):
            points.append((x * cos(rotation) - y * sin(rotation), x * sin(rotation) + y * cos(rotation)))
    return points + ring(0, 0, 18, 18, 42)


def point_order(points, seed):
    random = Random(seed)
    softened = [(x + random.gauss(0, 2.0), y + random.gauss(0, 2.0)) for x, y in points]
    return sorted(softened, key=lambda point: (atan2(point[1], point[0]), hypot(*point)))


def format_value(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def activation(times, values, duration, attribute="opacity"):
    return (
        f'<animate attributeName="{attribute}" dur="{duration}s" repeatCount="indefinite" '
        f'keyTimes="{times}" values="{values}"/>'
    )


def nameplate(index, name):
    # Each plate fades over the first and last 0.22 seconds of its phase.
    duration = 20
    start = index * 5
    stops = [(0, 0), (start + .65, 0), (start + 1.15, 1),
             (start + 4.0, 1), (start + 4.55, 0), (duration, 0)]
    times = ";".join(f"{time / duration:g}" for time, _ in stops)
    values = ";".join(str(opacity) for _, opacity in stops)
    return (
        f'<text x="1082" y="461" fill="{ROSE}" font-family="{MONO}" font-size="21" '
        f'text-anchor="middle" opacity="0">{escape(name)}{activation(times, values, duration)}</text>'
    )


def banner():
    states = [point_order(shape(), i + 9001) for i, shape in enumerate((eclipse, cathedral, bolt, blossom))]
    assert len({len(state) for state in states}) == 1
    random = Random(134)
    palette = ("#f7b4c7", "#f5d6e3", "#eb789c", "#d98acb", "#aa78a3")
    times = "0;.18;.25;.43;.5;.68;.75;.93;1"
    splines = ";".join("0.44 0 0.30 1" for _ in range(8))
    dots = []
    for points in zip(*states):
        x0, y0 = points[0]
        radius = random.choice((1.2, 1.45, 1.9, 2.15, 2.65))
        fill = random.choice(palette)
        opacity = .50 + .47 * random.random()
        dots.append(f'<circle cx="{format_value(x0)}" cy="{format_value(y0)}" r="{radius}" fill="{fill}" opacity="{opacity:.2f}">')
        for axis, name in enumerate(("cx", "cy")):
            p = [format_value(point[axis]) for point in points]
            values = ";".join([p[0], p[0], p[1], p[1], p[2], p[2], p[3], p[3], p[0]])
            dots.append(f'<animate attributeName="{name}" dur="20s" repeatCount="indefinite" keyTimes="{times}" values="{values}" calcMode="spline" keySplines="{splines}"/>')
        dots.append("</circle>")
    body = f"""
<defs>
  <linearGradient id="card" x2="1" y2="1"><stop stop-color="#1e111d"/><stop offset="1" stop-color="#100c16"/></linearGradient>
  <radialGradient id="light"><stop stop-color="#7b2f55" stop-opacity=".46"/><stop offset="1" stop-color="#34192f" stop-opacity="0"/></radialGradient>
  <radialGradient id="left-glow"><stop stop-color="#61213e" stop-opacity=".27"/><stop offset="1" stop-color="#140a15" stop-opacity="0"/></radialGradient>
  <pattern id="dots" width="18" height="18" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" fill="#ab7b98" opacity=".23"/></pattern>
</defs>
<rect x="4" y="4" width="1432" height="522" rx="25" fill="url(#card)" stroke="#674659" stroke-width="2"/>
<path d="M24 64h1392" stroke="#674659"/>
<ellipse cx="360" cy="305" rx="378" ry="223" fill="url(#left-glow)"/>
<path d="M678 491V290c0-84 31-141 104-198m-74 399V300c0-72 25-113 74-163m-42 354V301c0-55 13-94 42-119" fill="none" stroke="#6e435f" stroke-opacity=".35"/>
<path d="m61 26 9 9-9 9-9-9z" fill="none" stroke="{ROSE}" stroke-width="2"/>
<text x="91" y="42" fill="{TEXT}" font-family="{MONO}" font-size="23">iriss-dev / profile</text>
<text x="1382" y="42" fill="{SOFT}" font-family="{MONO}" font-size="22" text-anchor="end">github.com/iriss-dev</text>
<rect x="782" y="92" width="599" height="398" rx="20" fill="#160d1a" stroke="#594054"/>
<rect x="783" y="93" width="597" height="396" rx="20" fill="url(#dots)"/>
<ellipse cx="1082" cy="270" rx="283" ry="180" fill="url(#light)"/>
<circle cx="1082" cy="270" r="155" fill="none" stroke="#603e56" stroke-dasharray="2 8"/>
<g class="moving">
  <animateTransform attributeName="transform" type="rotate" from="0 1082 270" to="360 1082 270" dur="46s" repeatCount="indefinite"/>
  <path d="M1082 115a155 155 0 0 1 92 31M1082 425a155 155 0 0 1 -92 -31" fill="none" stroke="#db7fa2" stroke-opacity=".52" stroke-width="1.3" stroke-linecap="round"/>
</g>
<circle cx="1082" cy="270" r="169" fill="none" stroke="#483047"/>
<path d="M811 120v16m0-16h16m525 0h-16m16 0v16m0 323v-16m0 16h-16m-525 0h16m-16 0v-16" fill="none" stroke="#9c6d87"/>
<path d="M64 143h47" stroke="{ROSE}" stroke-width="2"/>
<text x="129" y="151" fill="{ROSE}" font-family="{MONO}" font-size="23">FOUNDER OF STROMSTUDIOS</text>
<text x="57" y="320" fill="{TEXT}" font-family="Georgia, serif" font-size="166" letter-spacing="-9">Iris<tspan fill="{ROSE}">.</tspan></text>
<text x="64" y="381" fill="{TEXT}" font-family="system-ui, sans-serif" font-weight="700" font-size="36">Security &amp; systems engineering</text>
<text x="67" y="426" fill="{SOFT}" font-family="system-ui, sans-serif" font-size="26">Embedded firmware · Roblox · Discord</text>
<path d="M64 474h116m8 0h34" stroke="#8e526e" stroke-width="2"/>
<g class="moving" transform="translate(1082 270)">
{chr(10).join(dots)}
</g>
<g class="moving">
{''.join(nameplate(i, name) for i, name in enumerate(("ECLIPSE", "CATHEDRAL", "STROMSTUDIOS", "KOHARU")))}
</g>
<g class="still"><circle cx="1082" cy="270" r="112" fill="none" stroke="{ROSE}" stroke-width="2"/><text x="1082" y="461" fill="{ROSE}" font-family="{MONO}" font-size="21" text-anchor="middle">ECLIPSE</text></g>
"""
    save("iris-morph.svg", 1440, 530, "Iris — a particle illustration transforms between an eclipse, a cathedral, the StromStudios bolt and a Koharu blossom", body)


def phase(index, total, seconds):
    duration = total * seconds
    start = index * seconds
    if index == 0:
        stops = [(0, 1), (seconds - .36, 1), (seconds, 0), (duration - .36, 0), (duration, 1)]
        initial = 1
    else:
        stops = [(0, 0), (start - .36, 0), (start, 1), (start + seconds - .36, 1),
                 (start + seconds, 0)]
        initial = 0
        if start + seconds < duration:
            stops.append((duration, 0))
    times = ";".join(f"{tick / duration:.5f}" for tick, _ in stops)
    values = ";".join(str(value) for _, value in stops)
    return initial, activation(times, values, duration)


def workbench():
    scenes = (
        ("INMAP", "Scope before assessment", "Declared targets first. Masked credentials in local reports.",
         "Network assessment · Python / Rust", "#ed9cb8"),
        ("AXIS", "From evidence to recovery", "Contain disruptive changes. Restore state and keep an audit trail.",
         "Discord security · StromStudios", "#c7b6e8"),
        ("KHORA", "Show the limits of a test", "Record what ran in simulation and what still needs the bench.",
         "Robotics and firmware · RP2040", "#9dcfd0"),
    )

    def scene_content(name, heading, note, context, color, typed=False):
        reveal = ' clip-path="url(#type)"' if typed else ''
        return f"""
<path d="m79 174 13 11-13 11" fill="none" stroke="{color}" stroke-width="3"/>
<text x="112" y="192" fill="{color}" font-family="{MONO}" font-size="25">{escape(name)}</text>
<text x="66" y="249" fill="{TEXT}" font-family="Georgia, serif" font-size="44"{reveal}>{escape(heading)}</text>
<text x="69" y="296" fill="#e6d4e1" font-family="system-ui, sans-serif" font-size="26">{escape(note)}</text>
<rect x="912" y="145" width="454" height="160" rx="15" fill="#25182a" stroke="#56394d"/>
<path d="M941 191h48" fill="none" stroke="{color}" stroke-width="2"/>
<text x="942" y="237" fill="{TEXT}" font-family="{MONO}" font-size="22">{escape(context)}</text>
<text x="941" y="276" fill="{SOFT}" font-family="{MONO}" font-size="19">Engineering decision</text>"""

    groups = []
    for index, scene in enumerate(scenes):
        initial, animate = phase(index, len(scenes), 5)
        groups.append(f'<g opacity="{initial}">{animate}{scene_content(*scene, typed=True)}</g>')
    body = f"""
<defs>
  <linearGradient id="board" x2="1" y2="1"><stop stop-color="#211421"/><stop offset="1" stop-color="#100e19"/></linearGradient>
  <clipPath id="type"><rect x="61" y="200" width="830" height="74">
    <animate attributeName="width" dur="5s" repeatCount="indefinite" keyTimes="0;.1;.26;1" values="0;0;830;830"/>
  </rect></clipPath>
</defs>
<rect x="4" y="4" width="1432" height="352" rx="23" fill="url(#board)" stroke="#694657" stroke-width="2"/>
<path d="M24 64h1392M63 120h1312" stroke="#614453"/>
<path d="m61 26 9 9-9 9-9-9z" fill="none" stroke="{ROSE}" stroke-width="2"/>
<text x="91" y="42" fill="{TEXT}" font-family="{MONO}" font-size="22">iriss-dev / workbench</text>
<text x="66" y="104" fill="{SOFT}" font-family="{MONO}" font-size="20">ENGINEERING NOTES</text>
<g class="moving">
  {''.join(groups)}
  <line x1="64" y1="328" x2="64" y2="328" stroke="#9a5676" stroke-opacity=".78" stroke-width="1">
    <animate attributeName="x2" from="64" to="1366" dur="5s" repeatCount="indefinite"/>
  </line>
</g>
<g class="still">{scene_content(*scenes[0])}</g>
"""
    save("iris-workbench.svg", 1440, 360, "Engineering notes about authorized assessment, service recovery and hardware validation", body)


def stack():
    encoded = b64encode((ASSETS / "iris-stack.png").read_bytes()).decode("ascii")
    accents = ("#df8cab", "#b79bdb", "#8cc6c8", "#d69f93")
    groups = []
    for index, color in enumerate(accents):
        left = 42 + (index % 2) * 684
        top = 85 + (index // 2) * 169
        initial, animate = phase(index, len(accents), 4)
        groups.append(f'''
<g opacity="{initial}">
  {animate}
  <rect x="{left}" y="{top}" width="669" height="156" rx="15" fill="none" stroke="{color}" stroke-width="2"/>
  <path d="M{left + 29} {top + 27}h31" stroke="{color}" stroke-width="3" stroke-linecap="round"/>
</g>''')
    body = f'''
<image href="data:image/png;base64,{encoded}" width="1440" height="452"/>
<g class="moving">{''.join(groups)}</g>
'''
    save("iris-stack-motion.svg", 1440, 452, "Language groups highlighted by application: systems, assessment, web services, and communities", body)


if __name__ == "__main__":
    banner()
    workbench()
    stack()
