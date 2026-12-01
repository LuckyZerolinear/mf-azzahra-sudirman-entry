"""Release Notes From Real Life - entry program.

Writes the release-notes text to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, default /output), creating the directory first
when it is missing. Stdlib only, no network, deterministic: every
run writes exactly the same bytes.
"""
import os

TEXT = "Version 4.7.2\n\nAdded: Ability to remember names within 30 seconds of introduction; sourdough starter now self-sustaining; one (1) consistent sleep schedule, cached but rarely loaded. Fixed: Reply-all disasters reduced 80 percent; gluten intolerance no longer announced unprompted. Known issues: Lower back still throws warnings after 10k steps; small talk module crashes when asked about the weather; capacity for patience drops sharply after 9pm. Patch notes for aging knees scheduled Q3, pending approval from health insurance."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
