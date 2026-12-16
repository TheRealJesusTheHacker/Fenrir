"""Palette tests for the Fenrir boot UI.

The boot UI wears Fenrir's OWN palette — iron grey, chain
steel, blood red — by the owner's call for this tool at the
v0.7.0 rename (2026-12-14). Three disciplines are pinned
here:

- every text pairing the stylesheet renders clears the 4.5:1
  contrast floor (steel-on-iron is proved, not assumed);
- the exact constants are literal-pinned, so a silent palette
  drift fails the suite;
- the steel is present ON PURPOSE: the primary constant is
  a near-neutral chain steel by design, asserted here so a
  future sweep draining it back to fleet colors fails loudly
  instead of silently "fixing" Fenrir.
"""

from __future__ import annotations

from fenrir.bootui import theme
from fenrir_portable import theme as portable_theme

_PINNED = {
    "BG": "#0b0b0d",
    "PANEL": "#16171a",
    "PANEL_BORDER": "#33373d",
    "TEXT": "#f2f3f4",
    "TEXT_FAINT": "#a6adb5",
    "STEEL": "#b7c0c9",
    "STEEL_DARK_TEXT": "#0b0d0f",
    "SILVER": "#dde3e8",
    "ENERGY": "#f2f6f9",
    "INPUT_BG": "#0f1012",
    "DISABLED_TEXT": "#8a9199",
    "RED": "#a61e1e",
    "RED_TEXT": "#ffffff",
}


def _palette():
    return {
        name: getattr(theme, name)
        for name in dir(theme)
        if name.isupper()
        and isinstance(getattr(theme, name), str)
        and getattr(theme, name).startswith("#")
    }


def test_the_palette_constants_are_pinned():
    assert _palette() == _PINNED


def test_every_text_pair_meets_the_contrast_floor():
    for foreground, background in theme.TEXT_PAIRS:
        ratio = theme.contrast_ratio(foreground, background)
        assert ratio >= 4.5, (
            f"{foreground} on {background} is {ratio:.2f}:1 — "
            "below the 4.5:1 floor"
        )


def test_the_energy_highlight_meets_the_contrast_floor():
    # ENERGY is the canonical set's hot highlight; its pairings
    # (on BG, on PANEL) are proven here even though the current
    # stylesheet spends it sparingly — the whole canonical set
    # is held to the floor, not just the pairs in TEXT_PAIRS.
    for background in (theme.BG, theme.PANEL):
        ratio = theme.contrast_ratio(theme.ENERGY, background)
        assert ratio >= 4.5, (
            f"ENERGY on {background} is {ratio:.2f}:1 — "
            "below the 4.5:1 floor"
        )


def test_the_steel_primary_is_neutral_by_design():
    # The presence/intent guard: Fenrir's primary IS chain
    # steel — a near-neutral grey with at most a cool cast,
    # never a hue of its own. If a palette sweep ever drains
    # this back toward the fleet green, this test is the loud
    # failure that stops it.
    h = theme.STEEL.lstrip("#")
    r, g, b = (int(h[i : i + 2], 16) for i in (0, 2, 4))
    assert max(r, g, b) - min(r, g, b) <= 24 and not (g > r + 12 and g > b + 12), (
        f"STEEL={theme.STEEL} (r={r}, g={g}, b={b}) is not "
        "the neutral chain steel the owner approved"
    )


def test_this_palette_is_the_portables():
    # One tool, one identity: until v0.6.0 the portable kept
    # the fleet palette and this test pinned the difference.
    # In v0.6.1 the portable joined the boot UI's canonical
    # set, and the pin now runs the other way — the two faces
    # of Fenrir agree, constant for constant.
    assert theme.STEEL == portable_theme.STEEL
    assert theme.BG == portable_theme.BG
    assert theme.TEXT == portable_theme.TEXT
    assert _palette() == {
        name: getattr(portable_theme, name)
        for name in dir(portable_theme)
        if name.isupper()
        and isinstance(getattr(portable_theme, name), str)
        and getattr(portable_theme, name).startswith("#")
    }


def test_font_stack_names_the_live_images_font():
    # The live image carries DejaVu Sans (fonts-dejavu-core in
    # the image definition); the boot UI's stack names it
    # between the Windows faces and the generic fallback.
    assert '"DejaVu Sans"' in theme.STYLESHEET
