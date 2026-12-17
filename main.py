import os

TEXT = """Toasted Fig Vanilla-Coffee Room Scent (room only, never for skin)
Dry-toast 16g coarse-ground dark-roast coffee, 2 dried figs halved, and half a cinnamon stick in a dry pan over medium heat for 90 seconds, stirring, until the figs glisten.
Add 600ml water, 1 vanilla pod split with seeds scraped in, 12g vanilla sugar, 1 crushed green cardamom pod, and a 5cm strip of orange peel, pith removed.
Simmer uncovered at a bare tremble for 30 minutes, topping up with hot water so it never boils dry; do not leave unattended. Strain, cool, and re-simmer once the next day.
Scent: plush fig and caramelised vanilla fold around mellow coffee, lifted by orange and cardamom - a quiet luxury-hotel lobby, not a sharp espresso shot.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
