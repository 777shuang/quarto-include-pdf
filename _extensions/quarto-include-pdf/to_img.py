import pypdfium2
from pathlib import Path
from PIL import Image
from typing import cast
import subprocess

def pdf_to_img(input_path: Path, outdir: Path | None = None, page_num=1, dpi=300):
    if outdir is None:
        outdir = input_path.parent
    output_path = outdir / f"{input_path.stem}-{page_num}.png"

    if output_path.is_file() and input_path.stat().st_mtime <= output_path.stat().st_mtime:
        with Image.open(output_path) as img:
            if dpi == img.info.get("dpi"):
                # 画像がすでに生成されていたらスキップ
                return output_path

    page_num = int(page_num)
    dpi = int(dpi)
    with pypdfium2.PdfDocument(input_path) as pdf:
        page = pdf[page_num-1]
        bitmap = page.render(scale=dpi/72) #scale=1が72DPIに相当
        img = cast(Image.Image, bitmap.to_pil())
        img.save(output_path)
    return output_path