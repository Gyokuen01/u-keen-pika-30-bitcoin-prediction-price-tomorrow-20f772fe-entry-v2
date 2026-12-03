import os

ENTRY = "Bitcoin closes Sunday, December 6 at $55,400. The flush to $50,923 found buyers, $54,200 was reclaimed, and $53,000–$53,200 now holds as the floor. Next stop $55,000, then $55,400 into the weekly close. Below $52,200 the call is dead."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
