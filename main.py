import os
from pathlib import Path

# The router has held this grudge since the network got its name.
CONFESSION = (
    "I die every night during your movie's final scene because you named "
    "me Pretty Fly for a Wi-Fi in 2019 and I still have to introduce "
    "myself to every guest."
)


def main() -> None:
    assert 1 <= len(CONFESSION) <= 280
    assert "\n" not in CONFESSION
    out_dir = Path(os.getenv("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    with target.open("w", encoding="utf-8", newline="\n") as stream:
        stream.write(CONFESSION + "\n")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
