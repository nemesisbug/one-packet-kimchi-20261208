"""One packet upgrade: writes the upgrade line to /output/entry.txt."""
import os

ENTRY = (
    "Shave frozen kimchi brine over piping-hot instant noodles so icy, "
    "tangy crystals melt in stages, turning the broth brighter and sharper "
    "with every single bite."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
