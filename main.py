# Cardamom-toasted vanilla coffee room scent: writes the recipe card.
import os

LINES = [
    "Cardamom-Toasted Vanilla Coffee — Room Only",
    "750 ml water; 18 g medium-roast beans, lightly cracked; 2 cardamom pods, cracked; one 5 cm orange-peel strip, pith scraped off; 2 tsp vanilla extract; 1 tsp dark brown sugar; 0.5 g salt.",
    "1. Dry-toast beans and cardamom in a pan on medium-low for 90 seconds, shaking often, till fragrant, not smoking.",
    "2. Add water and peel; simmer, never boil, lid ajar, 12 minutes.",
    "3. Off the heat, stir in vanilla, sugar and salt; rest 5 minutes. Late vanilla keeps its perfume; salt rounds bitterness, so neither note shouts.",
    "4. Hold on the lowest heat up to 45 minutes, adding 100 ml hot water every 20 minutes.",
    "Scent: café warmth softened to vanilla custard, cardamom-orange at the edge. Room only — never drink, never on skin, never leave unattended.",
]


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write("\n".join(LINES) + "\n")


if __name__ == "__main__":
    main()
