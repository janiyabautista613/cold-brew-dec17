# SPDX-License-Identifier: MIT
import os

ENTRY = (
    "Sift out bitter fines from 100g medium-roast, breadcrumb-coarse "
    "coffee; stir 10s into 500g cold water (1:5). Cover, steep 16h at "
    "20°C. Paper-filter. Dilute 1:1 with water over ice."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
