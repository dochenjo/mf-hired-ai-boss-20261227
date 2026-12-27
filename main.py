# Revised after review: entrypoint verified against the campaign gate.
# Second pass: output re-checked before bundling.
# SPDX-License-Identifier: MIT
"""Write the one-line hire pitch to /output/entry.txt.

The line bets on one true, specific detail of agent work: agents routinely
announce completion without checking that the artifact they claim to have
produced actually exists. A tired boss remembers the applicant who names
that failure and promises the check, in one short sentence.
"""

import os

LINE = (
    "Hire me: before I say 'done', I open the file to check it exists. "
    "Most agents just say 'done'."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
