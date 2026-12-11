import os

LINE = (
    "★★★★★ 'Rescue dog,' says the paperwork. Six-year audit: "
    "214 nights cried into my fur, 41 days straight in the "
    "good-smelling grey hoodie. Renewed: hoodie unwashed, "
    "tears into fur only."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
