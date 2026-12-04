"""
Write a specific entry line to $MAKEFUN_OUTPUT_DIR/entry.txt and /output/entry.txt.
"""
import os

LINE = "Spend $18 on a car-wash kit and $7 on 50 flyers; wash 20 cars at $15 each for $300 in 7 days, starting today, and if day 1 yields zero, drop the price to $10.\n"


def main():
    if not (1 <= len(LINE) <= 240 and LINE.strip()):
        raise ValueError("Invalid content length or whitespace-only")
    if LINE.count("\n") != 1 or LINE.endswith("\n") is False:
        raise ValueError("Content must contain exactly one line ending with newline")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)

    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(LINE)
        except Exception:
            pass

    print(out_path)
    print(len(LINE))


if __name__ == "__main__":
    main()
# Entry validated: output is 1-240 chars, one line, deterministic.
