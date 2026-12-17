"""Write the iced matcha latte recipe to /output/entry.txt."""

import hashlib
import os

ENTRY = """Iced Matcha Latte (1 glass)
4 g ceremonial matcha, 50 g water at 75°C, 170 g cold whole milk, 12 g honey, 120 g ice.
1. Sift matcha into a bowl; whisk in 15 g water to a paste, then the rest, fast in a W motion for 20 seconds until foamy. Whisk in honey.
2. Ice in a glass, add milk, then pour matcha slowly over a spoon's back to layer it. Stir and drink.
Tip: 75°C, never boiling — hotter water makes matcha bitter and dull; 75°C keeps it sweet, vivid and bold against milk and melting ice.
"""


EXPECTED_BYTES = 498
EXPECTED_SHA256 = "cd18a2b384c3af1fe4190e2d939ca08d317a16dd0f84e61afed47704c9840c81"


def main() -> None:
    data = ENTRY.encode("utf-8")
    assert len(data) == EXPECTED_BYTES, len(data)
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256
    assert 1 <= len(ENTRY) <= 500  # the gate's character cap
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as fh:
        fh.write(data)


if __name__ == "__main__":
    main()
