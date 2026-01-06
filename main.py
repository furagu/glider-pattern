from pathlib import Path

import svg


def main():
    target_dir = Path(__file__).parent / "svg"

    variations = [
        {"size": 50, "spacing": 3},
    ]

    for args in variations:
        file_name = target_dir / f"{args['size']}x{args['spacing']}.svg"
        canvas = tattoo(**args)
        with open(file_name, "wt") as f:
            f.write(str(canvas))
        print(f"Written {file_name}")


def tattoo(size: int, spacing: int) -> svg.SVG:
    canvas = svg.SVG(
        width=100,
        height=100,
        elements=[
            cell(10, 10, 60),
        ],
    )
    return canvas


def cell(x: int, y: int, size: int, color: str = "black") -> svg.Element:
    return svg.Rect(
        x=x,
        y=y,
        width=size,
        height=size,
        fill=color,
    )


if __name__ == "__main__":
    main()
