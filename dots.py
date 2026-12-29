"""Day-dot drawing shared by both wallpaper generators."""


def draw_day(draw, cx, cy, radius, colors, ring=None, ring_width=0):
    """Draw one day. Two colors split the dot in half, for a gym-and-run day.

    `ring` outlines the dot, so today still reads as "you are here" when an
    activity color has replaced its usual fill.
    """
    bounds = [cx - radius, cy - radius, cx + radius, cy + radius]
    draw.ellipse(bounds, fill=colors[0])
    if len(colors) > 1:
        draw.pieslice(bounds, -90, 90, fill=colors[1])
    if ring:
        draw.ellipse(bounds, outline=ring, width=ring_width)
