"""The Fenrir boot UI palette and stylesheet — FENRIR'S OWN.

This is not the fleet's shared green/black. The boot UI wears
its namesake's identity: Fenrir, the great wolf of Norse
myth — iron grey, chain steel, and blood red. The palette is
the owner's own call for this tool, made at the v0.7.0 rename
(2026-12-14) — recorded here so no future sweep or editor
"corrects" Fenrir back to fleet colors. It is the same
palette ``fenrir_portable.theme`` carries: the portable app
and this boot UI share one identity, and a test pins the
agreement.

Steel-on-iron is worked for, not assumed: every
text/background pairing used here is held to a WCAG contrast
ratio of at least 4.5:1, computed from these constants by the
palette test, so a palette edit that breaks contrast fails
the suite instead of shipping. Blood red appears only as the
erase action's danger accent, in the exact pairing the
portable app already proved — and no highlight in this
palette sits close enough to that red to be mistaken for it.

The constants below are the canonical set for Fenrir — the
same values the palette test proves on its renders (worst
pairing 5.63:1). They are pinned literally by the palette
test; do not retune them locally.
"""

from __future__ import annotations

BG = "#0b0b0d"  # iron black — the dark the wolf waits in
PANEL = "#16171a"  # raised panels, iron grey
PANEL_BORDER = "#33373d"  # chain steel, dark link
TEXT = "#f2f3f4"  # iron white
TEXT_FAINT = "#a6adb5"  # muted steel grey (>= 4.5:1 on BG/PANEL)
STEEL = "#b7c0c9"  # chain steel: primary actions, headings, progress
STEEL_DARK_TEXT = "#0b0d0f"  # text on the steel itself
SILVER = "#dde3e8"  # bright chain steel: the second signature (titles, serial, PASS)
# The canonical hot highlight (18.10:1 on BG / 16.50:1 on
# PANEL, computed by the palette test): the lightest steel in
# the set — the chain's gleam — held for emphasis elements.
# Pinned and proven with the rest of the set so the full
# canonical palette lives in this one module.
ENERGY = "#f2f6f9"
INPUT_BG = "#0f1012"
# Disabled controls are exempt from WCAG contrast rules, but
# the house bar is a readable render: this still clears 4.5:1.
DISABLED_TEXT = "#8a9199"  # dull steel grey
RED = "#a61e1e"  # blood red, danger only: the final erase action
RED_TEXT = "#ffffff"  # text on the red accent

# Every (foreground, background) pairing the stylesheet renders
# text in. The palette test asserts each of these is >= 4.5:1.
TEXT_PAIRS = (
    (TEXT, BG),
    (TEXT, PANEL),
    (TEXT, INPUT_BG),
    (TEXT, PANEL_BORDER),  # the selected drive row: steel wash, TEXT on it
    (TEXT_FAINT, BG),
    (TEXT_FAINT, PANEL),
    (STEEL, BG),
    (STEEL, PANEL),
    (STEEL_DARK_TEXT, STEEL),
    (SILVER, BG),
    (SILVER, PANEL),
    (RED_TEXT, RED),
    (DISABLED_TEXT, PANEL),
    (DISABLED_TEXT, BG),
)


def contrast_ratio(foreground: str, background: str) -> float:
    """WCAG contrast ratio between two #rrggbb colors."""

    def luminance(hex_color: str) -> float:
        h = hex_color.lstrip("#")
        channels = [int(h[i : i + 2], 16) / 255.0 for i in (0, 2, 4)]

        def linear(c: float) -> float:
            return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

        r, g, b = (linear(c) for c in channels)
        return 0.2126 * r + 0.7152 * g + 0.0722 * b

    l1 = luminance(foreground)
    l2 = luminance(background)
    lighter, darker = max(l1, l2), min(l1, l2)
    return (lighter + 0.05) / (darker + 0.05)


STYLESHEET = f"""
QMainWindow, QWidget {{
    background-color: {BG};
    color: {TEXT};
    font-family: "Segoe UI", "DejaVu Sans", "Helvetica Neue", sans-serif;
    font-size: 14px;
}}
QLabel#brand {{
    font-size: 26px;
    font-weight: bold;
    color: {SILVER};
}}
QLabel#title {{
    font-size: 26px;
    font-weight: bold;
    color: {STEEL};
}}
QLabel#subtitle {{
    color: {TEXT_FAINT};
    font-size: 14px;
}}
QLabel#identity {{
    font-size: 22px;
    font-weight: bold;
    color: {TEXT};
}}
QLabel#serial {{
    font-size: 20px;
    font-weight: bold;
    color: {SILVER};
}}
QLabel#warning {{
    font-size: 16px;
    font-weight: bold;
    color: {TEXT};
}}
QLabel#verdictPass {{
    font-size: 22px;
    font-weight: bold;
    color: {SILVER};
}}
QLabel#verdictBad {{
    font-size: 22px;
    font-weight: bold;
    color: {TEXT};
}}
QFrame#panel {{
    background-color: {PANEL};
    border: 1px solid {PANEL_BORDER};
    border-radius: 8px;
}}
QListWidget {{
    background-color: {PANEL};
    border: 1px solid {PANEL_BORDER};
    border-radius: 8px;
    padding: 6px;
    outline: 0;
}}
QListWidget::item {{
    padding: 10px;
    border-radius: 6px;
    color: {TEXT};
}}
QListWidget::item:selected {{
    background-color: {PANEL_BORDER};
    color: {TEXT};
}}
QListWidget::item:disabled {{
    color: {TEXT_FAINT};
}}
QLineEdit {{
    background-color: {INPUT_BG};
    border: 1px solid {PANEL_BORDER};
    border-radius: 6px;
    padding: 8px;
    color: {TEXT};
    selection-background-color: {PANEL_BORDER};
}}
QPlainTextEdit {{
    background-color: {PANEL};
    border: 1px solid {PANEL_BORDER};
    border-radius: 8px;
    padding: 8px;
    color: {TEXT};
}}
QPushButton {{
    background-color: {PANEL};
    border: 1px solid {PANEL_BORDER};
    border-radius: 6px;
    padding: 10px 18px;
    color: {TEXT};
}}
QPushButton:hover {{
    border-color: {SILVER};
}}
QPushButton:disabled {{
    color: {DISABLED_TEXT};
    border-color: {PANEL};
}}
QPushButton#primary {{
    background-color: {STEEL};
    color: {STEEL_DARK_TEXT};
    font-weight: bold;
    border: none;
}}
QPushButton#primary:disabled {{
    background-color: {PANEL};
    color: {DISABLED_TEXT};
}}
QPushButton#danger {{
    background-color: {RED};
    color: {RED_TEXT};
    font-weight: bold;
    border: none;
}}
QProgressBar {{
    background-color: {PANEL};
    border: 1px solid {PANEL_BORDER};
    border-radius: 6px;
    height: 22px;
    text-align: center;
    color: {TEXT};
}}
QProgressBar::chunk {{
    background-color: {STEEL};
    border-radius: 5px;
}}
QRadioButton {{
    color: {TEXT};
    spacing: 8px;
    padding: 6px 4px;
}}
QRadioButton::indicator {{
    width: 16px;
    height: 16px;
    border-radius: 8px;
    border: 2px solid {TEXT_FAINT};
    background-color: {INPUT_BG};
}}
QRadioButton::indicator:checked {{
    border-color: {STEEL};
    background-color: {STEEL};
}}
QComboBox {{
    background-color: {INPUT_BG};
    border: 1px solid {PANEL_BORDER};
    border-radius: 6px;
    padding: 8px;
    color: {TEXT};
}}
QComboBox QAbstractItemView {{
    background-color: {PANEL};
    color: {TEXT};
    selection-background-color: {PANEL_BORDER};
}}
"""
