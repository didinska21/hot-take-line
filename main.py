from pathlib import Path


ENTRY = "Approving an AI-written pull request because its AI-written tests pass is letting the author grade its own homework."


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
