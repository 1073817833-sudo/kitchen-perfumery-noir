#!/usr/bin/env python3
"""Write one original inspired-by perfume recipe to /output/entry.txt."""
import os
from pathlib import Path

RECIPE = """Noir Counter — original inspired-by spray (not the original formula). 30.0g, 16% aromatics: bitter coffee leads, vanilla rounds it, never dessert-sweet.

Weigh (0.01g scale) into amber glass: coffee absolute 1.90g, vanilla absolute 1.30g, jasmine absolute 0.40g, orange blossom absolute 0.25g, pear accord 0.20g, pink pepper oil 0.08g, patchouli 0.27g, cedarwood 0.40g, perfumer's alcohol 25.20g.

1) Warm thick coffee/vanilla in your hand. Stir patchouli, cedar, vanilla, then coffee into 10g alcohol till dissolved. 2) Add jasmine, orange blossom. 3) Pear, pink pepper last, then remaining alcohol; cap, shake 1 min. Coffee:vanilla ~3:2 keeps the bite; florals/pear lift, woods ground.

Macerate sealed, cool/dark, 3 weeks, shaking daily week one. Cure 1 week; paper-filter into a spray bottle. Store dark/cool.

Patch test: one spray inside elbow, wait 24-48h; stop if itching/redness. Jasmine/coffee/pink pepper may irritate sensitive skin. Avoid eyes/broken skin; flammable till dry."""

def main() -> None:
    text = RECIPE.strip()
    assert 1 <= len(text) <= 1000, len(text)
    assert "http" not in text.lower() and "www." not in text.lower()
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    candidates = [Path(override)] if override else [Path("/output"), Path("output")]
    last_error = None
    for directory in candidates:
        try:
            directory.mkdir(parents=True, exist_ok=True)
            (directory / "entry.txt").write_text(text, encoding="utf-8")
            print(f"wrote {len(text)} characters to {directory / 'entry.txt'}")
            return
        except OSError as exc:
            last_error = exc
    raise last_error

if __name__ == "__main__":
    main()
