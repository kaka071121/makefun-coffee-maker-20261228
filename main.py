from pathlib import Path

ENTRY = "7 AM review: the human staggered in, pressed every button twice, and thanked the machine that wasn't even on."

def main():
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)

if __name__ == "__main__":
    main()
