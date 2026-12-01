"""Build the review ZIP, Windows companion ZIP, and optional listing screenshot."""

import argparse
import hashlib
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

from PIL import Image, ImageDraw, ImageFont, ImageOps


ROOT = Path(__file__).resolve().parent.parent
EXT = ROOT / "extension"
CHROME = EXT / "chrome"


def build_icons():
    icons = CHROME / "icons"
    icons.mkdir(exist_ok=True)
    icon = Image.new("RGBA", (256, 256))
    draw = ImageDraw.Draw(icon)
    draw.rounded_rectangle((13, 13, 242, 242), radius=57, fill="#184e3a")
    draw.line([(66, 82), (190, 82)], fill="#fff9e8", width=13)
    draw.rounded_rectangle((85, 89, 177, 198), radius=24, outline="#fff9e8", width=11)
    draw.line([(103, 147), (158, 147)], fill="#cfb77c", width=10)
    for size in (16, 32, 48, 128):
        icon.resize((size, size), Image.Resampling.LANCZOS).save(icons / f"{size}.png")


def zip_files(target, files):
    with ZipFile(target, "w", ZIP_DEFLATED, compresslevel=8) as archive:
        for source, name in files:
            archive.write(source, name)
    with ZipFile(target) as archive:
        if archive.testzip() is not None:
            raise ValueError(f"ZIP validation failed: {target}")


def make_screenshot(panel, mockup, dest):
    canvas = Image.new("RGB", (1280, 800), "#f5f0e5")
    panel = Image.open(panel).convert("RGB")
    panel.thumbnail((438, 742), Image.Resampling.LANCZOS)
    mockup = ImageOps.fit(Image.open(mockup).convert("RGB"), (725, 562))
    canvas.paste(panel, (833, 29))
    canvas.paste(mockup, (47, 181))
    draw = ImageDraw.Draw(canvas)
    fonts = Path("C:/Windows/Fonts")
    title = ImageFont.truetype(str(fonts / "georgia.ttf"), 52)
    body = ImageFont.truetype(str(fonts / "arial.ttf"), 23)
    draw.text((46, 43), "eGift Studio", fill="#18382b", font=title)
    draw.text((48, 123), "Tạo mockup và file in từ thanh bên Chrome", fill="#425746", font=body)
    canvas.save(dest)


def main():
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("--panel", type=Path)
    args.add_argument("--mockup", type=Path)
    options = args.parse_args()
    if bool(options.panel) != bool(options.mockup):
        args.error("Supply both --panel and --mockup to build a listing screenshot.")
    build_icons()
    version = json.loads((CHROME / "manifest.json").read_text(encoding="utf-8"))["version"]
    release = ROOT / "dist" / f"egift-{version}"
    release.mkdir(parents=True, exist_ok=True)
    chrome = release / f"egift-chrome-{version}.zip"
    windows = release / f"egift-windows-{version}.zip"
    extension_paths = (
        "manifest.json", "background.js", "panel.html", "panel.css", "panel.js",
        "icons/16.png", "icons/32.png", "icons/48.png", "icons/128.png",
    )
    zip_files(chrome, [(CHROME / f, f) for f in extension_paths])
    workspace = [
        "extension/runner.py", "extension/README.md", "extension/PRIVACY.md",
        "extension/windows/requirements.txt", ".gitignore",
        "skill/tao-mau-binh/SKILL.md", "skill/tao-mau-binh/references/quy-cach.md",
        "skill/tao-mau-binh/scripts/export.py", ".agents/skills/tao-mau-binh/SKILL.md",
        "images/anh-phoi-mau/style1.png", "images/anh-phoi-mau/style2.png",
        "images/anh-tham-chieu/style1-ty-le-da-duyet.png",
        "images/anh-tham-chieu/style2-kich-thuoc.png", "images/anh-tham-chieu/style2-chi-tiet-phoi.png",
        "images/output/.gitkeep", "images/test/.gitkeep",
    ]
    zip_files(windows, [
        (EXT / "windows" / "Install.ps1", "Install.ps1"),
        (EXT / "windows" / "Install.cmd", "Install.cmd"),
        (EXT / "windows" / "Start-eGift.cmd", "workspace/Start-eGift.cmd"),
        (EXT / "README.md", "HUONG-DAN.md"),
        *[(ROOT / file, f"workspace/{file}") for file in workspace],
    ])
    outputs = [chrome, windows]
    if options.panel:
        screenshot = release / "anh-chrome-web-store-1280x800.png"
        make_screenshot(options.panel, options.mockup, screenshot)
        outputs.append(screenshot)
    (release / "SHA256SUMS.txt").write_text(
        "".join(f"{hashlib.sha256(item.read_bytes()).hexdigest()}  {item.name}\n" for item in outputs),
        encoding="ascii",
    )
    for item in outputs:
        print(item.relative_to(ROOT))


if __name__ == "__main__":
    main()
