"""Palette tests for Fenrir Portable.

Fenrir wears its OWN palette — iron grey, chain steel, blood
red — by the owner's call for this tool at the v0.7.0 rename
(2026-12-14). Since v0.6.1 the portable carries the same
canonical identity as the boot UI. The disciplines pinned
here:

- the exact constants are literal-pinned, so a silent palette
  drift fails the suite;
- every text pairing the stylesheet renders clears the 4.5:1
  contrast floor (steel-on-iron is proved, not assumed);
- this palette AGREES with the boot UI's, constant for
  constant — one tool, one identity, so the two faces of
  Fenrir cannot drift apart in dress;
- the steel is present ON PURPOSE (a future sweep draining
  Fenrir back to fleet colors fails loudly here), and the
  fleet green is gone;
- the blood red is the danger pairing, unchanged in role.
"""

from __future__ import annotations

from fenrir.bootui import theme as bootui_theme
from fenrir_portable import theme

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


def _palette(module):
    return {
        name: getattr(module, name)
        for name in dir(module)
        if name.isupper()
        and isinstance(getattr(module, name), str)
        and getattr(module, name).startswith("#")
    }


def test_the_palette_constants_are_pinned():
    assert _palette(theme) == _PINNED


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


def test_this_palette_is_the_boot_uis():
    # One tool, one identity (v0.6.1): the portable app and the
    # boot UI pin the same canonical set. If either module's
    # constants move, this test — and its mirror in the boot
    # UI's palette tests — fails until both agree again.
    assert _palette(theme) == _palette(bootui_theme)
    assert theme.TEXT_PAIRS == bootui_theme.TEXT_PAIRS


def test_the_steel_primary_is_neutral_by_design():
    # The presence/intent guard: Fenrir's primary IS chain
    # steel — a near-neutral grey with at most a cool cast,
    # never a hue of its own. If a palette sweep ever drains
    # this back toward the fleet green (or anywhere else with
    # a strong hue), this test is the loud failure that stops
    # it.
    h = theme.STEEL.lstrip("#")
    r, g, b = (int(h[i : i + 2], 16) for i in (0, 2, 4))
    assert max(r, g, b) - min(r, g, b) <= 24 and not (g > r + 12 and g > b + 12), (
        f"STEEL={theme.STEEL} (r={r}, g={g}, b={b}) is not "
        "the neutral chain steel the owner approved"
    )


def test_the_fleet_green_is_gone():
    # The portable wore the fleet green/black until v0.6.0.
    # Fenrir's own identity replaced it: the fleet green and
    # the old near-black green background appear nowhere in
    # the palette or the rendered stylesheet.
    palette = _palette(theme)
    assert "GREEN" not in palette
    assert "#2ee06f" not in palette.values()
    assert "#2ee06f" not in theme.STYLESHEET
    assert "#060a07" not in palette.values()
