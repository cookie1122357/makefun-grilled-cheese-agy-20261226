from pathlib import Path


def main() -> None:
    """Write the one-line grilled cheese recipe to /output/entry.txt."""
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    recipe = "Spread mayonnaise on the outside of two sourdough slices, tuck sharp cheddar and Gruyère between them, then cook over low heat under a heavy pan until the crust crackles and the cheese pulls strings."
    output_path.write_text(recipe + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
