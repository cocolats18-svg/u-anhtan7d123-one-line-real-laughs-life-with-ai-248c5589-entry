import os

LINE = (
    "Hands covered in flour, I dictate my shopping list to my assistant: "
    "'Eggs, milk, timer—stop, STOP, why is there jazz in my kitchen?'"
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
