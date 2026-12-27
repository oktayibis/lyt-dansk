# The app's street as SVG: the same houses, gull and colours as its Today screen (StreetArt.swift).
WALLS = ["#D9912B", "#B7432F", "#3F78B5", "#5E9477", "#D97A5F", "#C9A44A", "#7B5EA0", "#2F8C8C", "#C2506B", "#6A86B8"]
ROOFS = ["pointed", "stepped", "mansard", "pointed", "stepped", "pointed", "mansard", "stepped", "pointed", "mansard"]
RISE = [10, 0, 26, 4, 18, 0, 22, 8, 0, 14]
# How many windows are lit in each house.
LIT = [4, 2, 5, 3, 5, 1, 4, 3, 5, 2]
W, GROUND, PITCH = 104, 230, 112
TRIM, OUTLINE, SLATE, LIGHT, DARK = "#F4E9D2", "#0D1526", "#24304D", "#FFCB5C", "#131C33"

def window(x, y, lit):
    bars = "#A86A12" if lit else "#43527A"
    return (f'<rect x="{x}" y="{y}" width="22" height="28" rx="2" fill="{LIGHT if lit else DARK}"/>'
            f'<path d="M{x + 11} {y}v28M{x} {y + 13}h22" stroke="{bars}" stroke-width="2"/>'
            f'<path d="M{x - 2} {y + 30}h26" stroke="{TRIM}" stroke-width="3"/>')

def house(i):
    top, wall = 78 - RISE[i], WALLS[i]
    out = [f'<rect y="{top}" width="{W}" height="{GROUND - top}" fill="{wall}"/>']
    if ROOFS[i] == "pointed":
        out.append(f'<path d="M0 {top + .5}L52 {top - 50}L{W} {top + .5}Z" fill="{wall}"/>'
                   f'<path d="M-3 {top + 2}L52 {top - 51}L107 {top + 2}" fill="none" stroke="{OUTLINE}" stroke-width="6" stroke-linejoin="round"/>')
    elif ROOFS[i] == "stepped":
        for x in (0, 13, 26, 39):
            y = top - x - 10
            out.append(f'<rect x="{x}" y="{y}" width="{W - 2 * x}" height="{x + 10.5}" fill="{wall}"/>'
                       f'<path d="M{x - 2} {y}h14M{W - x - 12} {y}h14" stroke="{TRIM}" stroke-width="4"/>')
        out.append(f'<path d="M39 {top - 49}h26" stroke="{TRIM}" stroke-width="4"/>')
    else:
        out.append(f'<path d="M0 {top + .5}L16 {top - 46}H88L{W} {top + .5}Z" fill="{SLATE}"/>'
                   f'<path d="M32 {top + .5}V{top - 34}L52 {top - 50}L72 {top - 34}V{top + .5}Z" fill="{wall}"/>')
    places = [(20, top + 62), (62, top + 62), (20, top + 16), (62, top + 16), (41, top - 30)]
    out += [window(x, y, n < LIT[i]) for n, (x, y) in enumerate(places)]
    out.append(f'<path d="M40 230V200a12 12 0 0 1 24 0V230Z" fill="{OUTLINE}"/><circle cx="58" cy="214" r="1.8" fill="{LIGHT}"/>')
    return f'<g id="h{i}">{"".join(out)}</g>'

GULL = ('<path d="M50 88v18h9M64 88v18h9" fill="none" stroke="#F29A2E" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
        '<path d="M22 76L0 72L24 87Z" fill="#0D1526"/>'
        '<path d="M18 78C34 48 54 54 62 38C66 16 97 14 98 40C100 76 82 94 56 94C40 94 28 88 18 78Z" fill="#fff"/>'
        '<path d="M76 66C62 54 42 58 16 78C38 90 66 88 76 66Z" fill="#9DB0C8"/>'
        '<path d="M96 34L118 42L96 49Z" fill="#F29A2E"/><circle class="eye" cx="88" cy="35" r="3.6" fill="#0D1526"/>'
        '<path d="M69.1 36.1A15 15 0 0 1 96.3 25.4" fill="none" stroke="#E5384F" stroke-width="5" stroke-linecap="round"/>'
        '<rect x="63" y="31" width="13" height="19" rx="6.5" fill="#E5384F"/>')

def street():
    """Fifty houses, more than the widest screen shows, with the gull on the one in the middle."""
    count, middle = 50, 24
    left = -(middle * PITCH + W / 2)
    houses, glints = [], []
    for n in range(count):
        i, x = n % 10, left + n * PITCH
        houses.append(f'<use href="#h{i}" x="{x:g}"/>')
        glints += [f'<rect x="{x + dx - w / 2:g}" y="{252 + dy}" width="{w}" height="4" rx="2"/>'
                   for dx, dy, w in [(31, 4, 24), (73, 8, 18), (40, 15, 26), (82, 20, 16), (52, 11, 20)][:LIT[i]]]
    eaves = 78 - RISE[middle % 10]
    return (f'<svg class="street" viewBox="-2800 -70 5600 350" width="5600" height="350" aria-hidden="true" focusable="false">'
            f'<defs>{"".join(house(i) for i in range(10))}</defs>'
            f'<rect class="sea" x="-2800" y="248" width="5600" height="32"/>'
            f'{"".join(houses)}'
            f'<rect x="-2800" y="230" width="5600" height="18" fill="#55627F"/><rect x="-2800" y="230" width="5600" height="4" fill="#8492B0"/>'
            f'<g class="glints">{"".join(glints)}</g>'
            f'<g transform="translate(-36 {eaves - 51 - 65:g}) scale(.62)"><g class="gull">{GULL}</g></g></svg>')
