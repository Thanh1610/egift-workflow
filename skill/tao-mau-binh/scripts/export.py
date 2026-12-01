import argparse
from math import isfinite, pi
from pathlib import Path

from PIL import Image, ImageOps


PPI = 300
PIXELS_PER_MM = PPI / 25.4


def positive(value):
    number = float(value)
    if not isfinite(number) or number <= 0:
        raise argparse.ArgumentTypeError("Kích thước phải là số dương hữu hạn.")
    return number


def fit(path, size):
    with Image.open(path) as image:
        oriented = ImageOps.exif_transpose(image)
        ratio = (oriented.width / oriented.height) / (size[0] / size[1])
        if abs(ratio - 1) > .02:
            raise ValueError(f"{path}: tỷ lệ {oriented.size} lệch quá 2% so với {size}.")
        mode = "RGBA" if oriented.has_transparency_data else "RGB"
        return ImageOps.fit(oriented.convert(mode), size, Image.Resampling.LANCZOS)


def pixels(width, height):
    return tuple(max(1, round(mm * PIXELS_PER_MM)) for mm in (width, height))


def save(image, path, print_file=False):
    settings = {"dpi": (PPI, PPI)} if print_file else {}
    image.save(path, **settings)
    with Image.open(path) as saved:
        if saved.size != image.size or (
            print_file and any(abs(dpi - PPI) > .01 for dpi in saved.info["dpi"])
        ):
            raise RuntimeError(f"Thông số ảnh xuất sai: {path}")
    print(f"{path}  {image.width} x {image.height} px")


def edges_match(image):
    width, height = image.size
    left = image.crop((0, 0, 1, height)).tobytes()
    right = image.crop((width - 1, 0, width, height)).tobytes()
    return left == right


def join_edges(image):
    width, height = image.size
    band = max(2, round(width * .045))
    if band * 2 > width:
        raise ValueError("Vùng in quá hẹp để xử lý hai mép.")
    left = image.crop((0, 0, band, height))
    right = ImageOps.mirror(image.crop((width - band, 0, width, height)))
    for x in range(band):
        t = x / (band - 1)
        fade = .5 * (1 - t * t * (3 - 2 * t))
        a = left.crop((x, 0, x + 1, height))
        b = right.crop((x, 0, x + 1, height))
        image.paste(Image.blend(a, b, fade), (x, 0))
        image.paste(Image.blend(b, a, fade), (width - 1 - x, 0))
    if not edges_match(image):
        raise RuntimeError("Hai mép ngang của ảnh chưa khớp.")


def seam_proof(image):
    width, height = image.size
    middle = width // 2
    proof = Image.new(image.mode, image.size)
    proof.paste(image.crop((middle, 0, width, height)), (0, 0))
    proof.paste(image.crop((0, 0, middle, height)), (width - middle, 0))
    seam = width - middle
    if proof.crop((seam - 1, 0, seam, height)).tobytes() != proof.crop(
        (seam, 0, seam + 1, height)
    ).tobytes():
        raise RuntimeError("Hai cột pixel tại đường ghép khác nhau.")
    return proof


def main():
    parser = argparse.ArgumentParser(description="Xuất mockup và file in bình giữ nhiệt.")
    parser.add_argument("--style", choices=("1", "2"), required=True)
    parser.add_argument("--mode", choices=("wrap", "faces"), required=True)
    parser.add_argument("--mockup", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--art", type=Path)
    parser.add_argument("--height-mm", type=positive)
    width = parser.add_mutually_exclusive_group()
    width.add_argument("--top-mm", type=positive)
    width.add_argument("--width-mm", type=positive)
    parser.add_argument("--front", type=Path)
    parser.add_argument("--front-mm", nargs=2, type=positive)
    parser.add_argument("--back", type=Path)
    parser.add_argument("--back-mm", nargs=2, type=positive)
    args = parser.parse_args()

    outputs = [("mockup.png", fit(args.mockup, (1200, 1200)), False)]
    if args.mode == "faces":
        if not all((args.front, args.front_mm, args.back, args.back_mm)):
            parser.error("Cần --front, --front-mm, --back và --back-mm cho kiểu hai mặt.")
        outputs.extend([
            ("mat-truoc.png", fit(args.front, pixels(*args.front_mm)), True),
            ("mat-sau.png", fit(args.back, pixels(*args.back_mm)), True),
        ])
    else:
        if not args.art:
            parser.error("Cần --art cho kiểu quấn 360°.")
        top = args.top_mm or (70 if args.style == "1" else 73.7)
        height = args.height_mm or 155
        art = fit(args.art, pixels(args.width_mm or pi * top, height))
        join_edges(art)
        proof = seam_proof(art)
        outputs.extend([("in-360.png", art, True), ("kiem-mep.png", proof, False)])

    args.out.mkdir(parents=True, exist_ok=True)
    for name, image, print_file in outputs:
        save(image, args.out / name, print_file)


if __name__ == "__main__":
    main()
