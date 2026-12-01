import os

LINE = 'In my defense, you deployed at 4:59 PM on a Friday — I just gave the weekend the dramatic opening it deserved.'

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()

# Entry for the make.fun bounty: The Friday Afternoon Alibi (final)
