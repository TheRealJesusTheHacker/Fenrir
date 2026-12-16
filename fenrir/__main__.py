"""Run the Live Boot console: ``python3 -m fenrir``.

A thin shim over ``fenrir.live.main`` so the live image's
launcher has a single, obvious entry point. All of the behavior
— including the refusal to arm anything when this is not a
running live image — lives in ``fenrir.live``.
"""

from .live import main

if __name__ == "__main__":
    raise SystemExit(main())
