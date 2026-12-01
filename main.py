#!/usr/bin/env python3
"""Golden Hour Ramen: one pack of instant noodles, seriously upgraded.

Writes the complete recipe to /output/entry.txt (UTF-8, 1-1000 chars).
"""

import os

ENTRY = """GOLDEN HOUR RAMEN — one pack, ten minutes.

Use 1 pack chicken instant noodles + seasoning, 450 ml water, 1 tsp white miso, 1 tsp sesame oil, 1 tsp soy sauce, 1 tsp rice vinegar, 1/2 tsp chilli crisp, 100 g frozen prawns, 1 egg, 60 g cabbage, 4 spring onions, 1 lime wedge, 1 tsp sesame seeds.

1. Boil 450 ml water on high heat; stir in the seasoning sachet, miso, soy sauce and vinegar. 2. Add prawns and cabbage; simmer 2 min on medium heat. 3. Add noodles; cook 2 min, loosening them. 4. Crack in the egg, cover, cook 2 min on low heat for a soft yolk. 5. Take off heat; stir in sesame oil and chilli crisp. Serve in a warm bowl, topped with spring onions, sesame and lime.

Variations: mushrooms (100 g) + 1 tsp peanut butter, no prawns; or a fried egg + 1 tsp kimchi brine.

Tips: 1) Season the water, not the noodles. 2) Keep the boil gentle once noodles go in — fierce boiling makes them soggy. 3) Eat at once — the noodles keep drinking broth."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote /output/entry.txt ({len(ENTRY)} characters)")

if __name__ == "__main__":
    main()
