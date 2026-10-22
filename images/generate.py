"""Generate all devguide wiki SVG assets with one shared look: gradient cards, drawn line icons, phone-legible text.

Run: python3 images/generate.py   (writes next to this script)

Rule of thumb: GitHub shows images ~358px wide on phones, so the smallest text should be
>= 11px * (canvas width / 358).
"""
import os
from html import escape as X

OUT = os.path.dirname(os.path.abspath(__file__))
FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

# one accent per section; tiles and page strips share it so they pair visually
SECTION = {
    'start': ('#2a0b4d', '#5b1aa8', '#8e3ff0'),
    'protocol': ('#0b1a4a', '#1d4ed8', '#3b82f6'),
    'build': ('#062a33', '#0e6f86', '#14a3b8'),
    'relays': ('#3b1405', '#b4400c', '#ea7a23'),
    'tools': ('#052e16', '#15803d', '#22c55e'),
    'ideas': ('#3d0726', '#a3164f', '#e2457e'),
    'resources': ('#1a1450', '#3f37c9', '#6d64f0'),
}
NIGHT = ('#0d0b1f', '#1e1648', '#4c1590')


def defs(stops, gid='bg'):
    a, b, c = stops
    return f'''<defs>
    <linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{a}"/><stop offset="0.55" stop-color="{b}"/><stop offset="1" stop-color="{c}"/>
    </linearGradient>
    <marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#e6dafc"/></marker>
    <marker id="arrg" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#6ee7b7"/></marker>
  </defs>
  <style>text{{font-family:{FONT};fill:#fff}} .mono{{font-family:{MONO}}}</style>'''


# ---------- line icons, drawn in a ~64px box centred on 0,0 ----------
ICONS = {
    'rocket': '<path d="M0 -30 C14 -18 14 6 8 18 H-8 C-14 6 -14 -18 0 -30 Z"/><circle cx="0" cy="-8" r="6"/>'
              '<path d="M-9 6 L-19 20 L-8 18 M9 6 L19 20 L8 18 M-4 25 L0 32 L4 25"/>',
    'braces': '<path d="M-10 -28 C-20 -28 -20 -20 -20 -12 C-20 -4 -24 0 -30 0 C-24 0 -20 4 -20 12 C-20 20 -20 28 -10 28"/>'
              '<path d="M10 -28 C20 -28 20 -20 20 -12 C20 -4 24 0 30 0 C24 0 20 4 20 12 C20 20 20 28 10 28"/>',
    'cube': '<path d="M0 -30 L26 -16 V16 L0 30 L-26 16 V-16 Z M-26 -16 L0 -2 L26 -16 M0 -2 V30"/>',
    'key': '<circle cx="-12" cy="0" r="14"/><path d="M2 0 H30 M22 0 V12 M30 0 V9"/>',
    'server': '<rect x="-28" y="-28" width="56" height="22" rx="5"/><rect x="-28" y="6" width="56" height="22" rx="5"/>'
              '<path d="M-17 -17 H-15 M-17 17 H-15 M2 -17 H18 M2 17 H18"/>',
    'terminal': '<rect x="-30" y="-24" width="60" height="48" rx="7"/><path d="M-18 -8 L-8 0 L-18 8 M-2 10 H14"/>',
    'graph': '<circle cx="-18" cy="-16" r="8"/><circle cx="20" cy="-20" r="7"/><circle cx="-8" cy="22" r="8"/><circle cx="22" cy="16" r="6"/>'
             '<path d="M-11 -18 L13 -20 M-15 -8 L-10 14 M0 21 L16 17 M19 -13 L21 10 M-12 -10 L16 12"/>',
    'lock': '<rect x="-22" y="-4" width="44" height="34" rx="6"/><path d="M-13 -4 V-14 A13 13 0 0 1 13 -14 V-4 M0 8 V18"/>',
    'compass': '<circle r="29"/><path d="M11 -11 L4 4 L-11 11 L-4 -4 Z" stroke-linejoin="round"/>',
    'phone': '<rect x="-16" y="-30" width="32" height="60" rx="7"/><path d="M-5 21 H5"/>',
    'globe': '<circle r="29"/><path d="M-29 0 H29 M0 -29 C-14 -16 -14 16 0 29 C14 16 14 -16 0 -29"/>',
    'pulse': '<path d="M-30 4 H-14 L-6 -18 L4 22 L12 -2 H30"/>',
    'rss': '<circle cx="-18" cy="18" r="5"/><path d="M-24 -6 A30 30 0 0 1 6 24 M-24 -26 A50 50 0 0 1 26 24"/>',
    'bulb': '<path d="M-10 12 C-10 4 -20 -2 -20 -12 A20 20 0 0 1 20 -12 C20 -2 10 4 10 12 Z"/><path d="M-8 20 H8 M-5 28 H5"/>',
    'person': '<circle cx="0" cy="-12" r="12"/><path d="M-24 28 C-24 8 24 8 24 28"/>',
    'book': '<path d="M0 -18 C-10 -25 -22 -25 -30 -21 V24 C-22 20 -10 20 0 26 C10 20 22 20 30 24 V-21 C22 -25 10 -25 0 -18 Z M0 -18 V26"/>',
    'box': '<path d="M-28 -12 L0 -26 L28 -12 V14 L0 28 L-28 14 Z"/><path d="M-12 -4 H12"/>',
    'plug': '<path d="M-10 -30 V-14 M10 -30 V-14 M-20 -14 H20 V0 C20 12 10 18 0 18 C-10 18 -20 12 -20 0 Z M0 18 V30"/>',
}


def icon(name, cx, cy, size=64, disc=True, color='#ffffff', sw=7):
    """A line icon centred at cx,cy, optionally on a translucent disc."""
    s = size / 64
    d = f'<circle cx="{cx}" cy="{cy}" r="{size * 0.78:.0f}" fill="#ffffff" fill-opacity=".14" stroke="#ffffff" stroke-opacity=".35" stroke-width="2"/>' if disc else ''
    return (d + f'<g transform="translate({cx} {cy}) scale({s:.3f})" fill="none" stroke="{color}" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</g>')


def constellation(tx, ty, sc=1.0, op=.3):
    return (f'<g transform="translate({tx} {ty}) scale({sc})">'
            f'<g stroke="#ffffff" stroke-opacity="{op}" stroke-width="2.5" fill="none"><path d="M0 20 L100 0 L190 44 L120 98 L30 92 Z M100 0 L120 98 M30 92 L190 44"/></g>'
            f'<g fill="#ffffff" fill-opacity="{op + .3}"><circle cx="0" cy="20" r="7"/><circle cx="100" cy="0" r="9"/><circle cx="190" cy="44" r="7"/><circle cx="120" cy="98" r="10"/><circle cx="30" cy="92" r="6"/></g></g>')


def write(name, body):
    open(os.path.join(OUT, name), 'w').write(body)


# ---------- banner: title left, a signed event card right, tagline full width ----------
code = [
    ('{', '#e6dafc'),
    ('  "kind": 1,', '#ffffff'),
    ('  "content": "hello",', '#6ee7b7'),
    ('  "sig": "a91f…"', '#fcd34d'),
    ('}', '#e6dafc'),
]
lines = ''.join(f'<text x="758" y="{104 + i * 34}" font-size="28" class="mono" style="fill:{c};white-space:pre" xml:space="preserve">{X(t)}</text>' for i, (t, c) in enumerate(code))
write('banner.svg', f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="360" viewBox="0 0 1200 360" role="img" aria-label="Nostr Developer Guide: build on an open protocol">
  {defs(NIGHT)}
  <rect width="1200" height="360" rx="26" fill="url(#bg)" stroke="#ffffff" stroke-opacity=".12" stroke-width="2"/>
  <rect x="730" y="40" width="418" height="222" rx="18" fill="#000000" fill-opacity=".38" stroke="#ffffff" stroke-opacity=".25" stroke-width="2"/>
  <circle cx="760" cy="64" r="6" fill="#f87171"/><circle cx="780" cy="64" r="6" fill="#fbbf24"/><circle cx="800" cy="64" r="6" fill="#34d399"/>
  {lines}
  <text x="64" y="130" font-size="72" font-weight="800" letter-spacing="-2">Nostr Developer</text>
  <text x="64" y="208" font-size="72" font-weight="800" letter-spacing="-2">Guide</text>
  <text x="66" y="318" font-size="40" font-weight="500" fill-opacity=".92">Signed events. Dumb relays. Your code.</text>
</svg>
''')

# ---------- page header strips (1200x200 -> ~60px tall, ~20px text on phones) ----------
STRIPS = {
    'Quick-Start': ('start', 'rocket', 'Hello, Nostr in 5 minutes'),
    'Build-a-Client': ('start', 'phone', 'From hello world to a feed'),
    'Glossary': ('resources', 'book', 'Nostr terms, decoded'),
    'Protocol-Basics': ('protocol', 'braces', 'Events, kinds, filters, relays'),
    'NIP-98': ('protocol', 'lock', 'HTTP auth with Nostr keys'),
    'Libraries': ('build', 'cube', 'Pick a library'),
    'Extensions': ('build', 'key', 'Signers & login'),
    'Client-Implementations': ('build', 'phone', 'Open-source clients'),
    'Relay-Implementations': ('relays', 'server', 'Relay software in 2026'),
    'Tutorials': ('relays', 'rocket', 'Run a relay'),
    'Reverse-Proxy': ('relays', 'plug', 'TLS & WebSockets'),
    'Hosting': ('relays', 'globe', 'Where to host'),
    'Relay-Explorers': ('relays', 'pulse', 'Watch the network'),
    'NAK': ('tools', 'terminal', 'nak, the army knife'),
    'Websocat': ('tools', 'terminal', 'Raw WebSockets'),
    'Websocket-Test-Client': ('tools', 'globe', 'Poke relays in a browser'),
    'Snippets': ('tools', 'braces', 'Copy-paste recipes'),
    'RSS': ('tools', 'rss', 'RSS to Nostr'),
    'Social-Graph': ('build', 'graph', 'The social graph'),
    'Algorithms': ('ideas', 'bulb', 'Feeds & algorithms'),
    'Strong-Set': ('ideas', 'graph', 'The strong set (2023)'),
    'nosgraph': ('ideas', 'person', 'nosgraph (offline)'),
    'Profile': ('build', 'person', 'Profile metadata'),
    'hyper-nostr': ('ideas', 'box', 'hyper-nostr (archived)'),
    'fonstr': ('tools', 'server', 'fonstr: a tiny relay'),
    'Resources': ('resources', 'book', 'Docs & community'),
}
for page, (sec, ic, tag) in STRIPS.items():
    fs = min(64, int(1360 / len(tag)))  # keep long titles clear of the constellation
    write(f'hdr-{page}.svg', f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="200" viewBox="0 0 1200 200" role="img" aria-label="{X(tag)}">
  {defs(SECTION[sec])}
  <rect width="1200" height="200" rx="24" fill="url(#bg)" stroke="#ffffff" stroke-opacity=".12" stroke-width="2"/>
  {constellation(985, 52, .8, .25)}
  {icon(ic, 112, 100, size=64)}
  <text x="208" y="122" font-size="{fs}" font-weight="800" letter-spacing="-1">{X(tag)}</text>
</svg>
''')

# ---------- home tiles (2 per row; ~170px wide on phones) ----------
TILES = {
    'Build-a-Client': ('start', 'phone', 'Build a client', 'Login, feed, replies'),
    'Protocol-Basics': ('protocol', 'braces', 'Protocol', 'Events, kinds, NIPs'),
    'Libraries': ('build', 'cube', 'Libraries', 'JS, Rust, Go, Python…'),
    'Extensions': ('build', 'key', 'Signers', 'NIP-07, 46, 55'),
    'Relay-Implementations': ('relays', 'server', 'Relays', 'Run and pick one'),
    'NAK': ('tools', 'terminal', 'Tools', 'nak, websocat, recipes'),
}
for page, (sec, ic, title, sub) in TILES.items():
    write(f'tile-{page}.svg', f'''<svg xmlns="http://www.w3.org/2000/svg" width="480" height="240" viewBox="0 0 480 240" role="img" aria-label="{X(title)}: {X(sub)}">
  {defs(SECTION[sec], 't')}
  <rect width="480" height="240" rx="24" fill="url(#t)" stroke="#ffffff" stroke-opacity=".12" stroke-width="2"/>
  {icon(ic, 402, 70, size=52)}
  <text x="36" y="158" font-size="50" font-weight="800" letter-spacing="-1">{X(title)}</text>
  <text x="38" y="200" font-size="32" fill-opacity=".92">{X(sub)}</text>
</svg>
''')

# ---------- call-to-action button ----------
write('btn-start.svg', f'''<svg xmlns="http://www.w3.org/2000/svg" width="560" height="96" viewBox="0 0 560 96" role="img" aria-label="Start building">
  {defs(SECTION['start'])}
  <rect width="560" height="96" rx="48" fill="url(#bg)"/>
  <text x="280" y="61" font-size="36" font-weight="800" text-anchor="middle">Start building  →</text>
</svg>
''')


# ---------- shared diagram bits ----------
def pill(x, y, w, h, label, r=None, fs=23, mono=False):
    r = h / 2 if r is None else r
    cls = ' class="mono"' if mono else ''
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="#ffffff" fill-opacity=".12" stroke="#e6dafc" stroke-opacity=".7" stroke-width="2"/>'
            f'<text x="{x + w / 2}" y="{y + h / 2 + fs / 3}" font-size="{fs}" font-weight="700" text-anchor="middle"{cls}>{label}</text>')


def lab(y, t, x=32):
    return f'<text x="{x}" y="{y}" font-size="22" font-weight="700" fill="#e6dafc" style="fill:#e6dafc" letter-spacing="2">{t}</text>'


A = 'stroke="#e6dafc" stroke-width="3" fill="none" marker-end="url(#arr)"'
AG = 'stroke="#6ee7b7" stroke-width="3" fill="none" marker-end="url(#arrg)"'

# ---------- event anatomy (phone-first, stacked rows) ----------
ROWS = [
    ('id', 'sha256 of the serialized event', '#93c5fd'),
    ('pubkey', "author's key (hex)", '#ffffff'),
    ('created_at', 'unix seconds', '#ffffff'),
    ('kind', '1 note · 0 profile · 3 follows', '#fcd34d'),
    ('tags', '[["e", …], ["p", …]]', '#ffffff'),
    ('content', 'text, JSON or ciphertext', '#6ee7b7'),
    ('sig', 'schnorr signature over id', '#f9a8d4'),
]
ea = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="560" viewBox="0 0 640 560" role="img" aria-label="Anatomy of a Nostr event: id is the sha256 of the serialized event; pubkey is the author; created_at is unix seconds; kind says what it is; tags hold references; content holds the payload; sig is a schnorr signature over the id.">
  {defs(SECTION['protocol'])}
  <rect width="640" height="560" rx="24" fill="url(#bg)"/>''']
ea.append(lab(52, 'ONE EVENT · SIGNED JSON'))
for i, (k, v, c) in enumerate(ROWS):
    y = 78 + i * 66
    ea.append(f'<rect x="32" y="{y}" width="576" height="54" rx="12" fill="#000000" fill-opacity=".22"/>')
    ea.append(f'<text x="52" y="{y + 35}" font-size="24" font-weight="700" class="mono" style="fill:{c}">{k}</text>')
    ea.append(f'<text x="232" y="{y + 35}" font-size="23" fill-opacity=".92">{X(v)}</text>')
ea.append('</svg>\n')
write('event-anatomy.svg', '\n  '.join(ea))

# ---------- client <-> relay message flow ----------
mf = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="560" viewBox="0 0 640 560" role="img" aria-label="Client and relay talk JSON arrays over a WebSocket. The client sends EVENT to publish and the relay answers OK. The client sends REQ with filters and the relay streams EVENT messages, then EOSE when stored events are done, and keeps streaming new ones until the client sends CLOSE.">
  {defs(SECTION['protocol'])}
  <rect width="640" height="560" rx="24" fill="url(#bg)"/>''']
mf.append(pill(32, 32, 200, 60, 'Client', r=14, fs=26))
mf.append(pill(408, 32, 200, 60, 'Relay', r=14, fs=26))
mf.append('<path d="M132 100 V532 M508 100 V532" stroke="#ffffff" stroke-opacity=".35" stroke-width="3" stroke-dasharray="6 8"/>')
MSG = [
    ('→', '["EVENT", {…}]', A),
    ('←', '["OK", id, true, ""]', AG),
    ('→', '["REQ", "sub1", {filter}]', A),
    ('←', '["EVENT", "sub1", {…}]', AG),
    ('←', '["EOSE", "sub1"]', AG),
    ('←', '["EVENT", "sub1", {new}]', AG),
    ('→', '["CLOSE", "sub1"]', A),
]
for i, (d, t, st) in enumerate(MSG):
    y = 150 + i * 56
    path = f'M140 {y} H498' if d == '→' else f'M500 {y} H142'
    mf.append(f'<path d="{path}" {st}/>')
    col = '#ffffff' if d == '→' else '#a7f3d0'
    mf.append(f'<text x="320" y="{y - 12}" font-size="22" text-anchor="middle" class="mono" style="fill:{col}">{X(t)}</text>')
mf.append('</svg>\n')
write('message-flow.svg', '\n  '.join(mf))
print('ok')
