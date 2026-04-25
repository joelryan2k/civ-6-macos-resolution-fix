#!/usr/bin/env -S uv run
# /// script
# dependencies = [
#   "pyobjc-framework-Quartz",
# ]
# ///

from pathlib import Path
from Quartz import (
    CGMainDisplayID,
    CGDisplayPixelsWide,
    CGDisplayPixelsHigh,
)

APP_OPTIONS = Path(
    "~/Library/Application Support/Sid Meier's Civilization VI/"
    "Firaxis Games/Sid Meier's Civilization VI/AppOptions.txt"
).expanduser()


def replace_setting(text: str, key: str, value: int) -> str:
    lines = text.splitlines(keepends=True)

    for i, line in enumerate(lines):
        if line.strip().startswith(f"{key} "):
            newline = "\n" if line.endswith("\n") else ""
            lines[i] = f"{key} {value}{newline}"
            return "".join(lines)

    # If setting is missing, append it.
    if text and not text.endswith("\n"):
        text += "\n"

    return text + f"{key} {value}\n"


def main() -> None:
    display_id = CGMainDisplayID()
    width = CGDisplayPixelsWide(display_id)
    height = CGDisplayPixelsHigh(display_id)

    if not APP_OPTIONS.exists():
        raise FileNotFoundError(f"Could not find: {APP_OPTIONS}")

    original = APP_OPTIONS.read_text()
    updated = replace_setting(original, "RenderWidth", width)
    updated = replace_setting(updated, "RenderHeight", height)

    if updated == original:
        print("No changes needed.")
        return

    backup = APP_OPTIONS.with_suffix(APP_OPTIONS.suffix + ".bak")
    backup.write_text(original)

    APP_OPTIONS.write_text(updated)

    print(f"Updated {APP_OPTIONS}")
    print(f"Backup written to {backup}")
    print(f"RenderWidth  {width}")
    print(f"RenderHeight {height}")


if __name__ == "__main__":
    main()