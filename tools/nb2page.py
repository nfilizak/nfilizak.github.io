"""
Çalıştırılmış bir Jupyter defterini sitede bir ders sayfasına dönüştürür.
Convert an executed Jupyter notebook into a lesson page for this site.

Kullanım / Usage (site deposunun kök klasöründe / from the site repo root):

    conda activate gis
    python tools/nb2page.py ~/Documents/github/astro-python/lessons/istatistik/01_hatalar_ve_dagilimlar.ipynb \
        --slug istatistik-1 --title "İstatistik 1 · Ölçüm Hataları ve Dağılımlar" \
        --track stats --n 1 \
        --notebook lessons/istatistik/01_hatalar_ve_dagilimlar.ipynb

Oluşanlar / Creates:
    tr/dersler/<slug>.html                 ders sayfası / lesson page
    assets/lessons/<slug>/fig-NN.png       grafikler / figures

Gerekenler / Requires: nbconvert (jupyter)
"""

import argparse
import base64
import re
import subprocess
import sys
import tempfile
from pathlib import Path


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("ipynb")
    p.add_argument("--slug", required=True)
    p.add_argument("--title", required=True)
    p.add_argument("--track", required=True, help="stats | viz | ml")
    p.add_argument("--n", type=int, required=True)
    p.add_argument("--notebook", required=True, help="astro-python deposundaki yol")
    p.add_argument("--lang", default="tr")
    a = p.parse_args()

    root = Path(__file__).resolve().parents[1]
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run([sys.executable, "-m", "jupyter", "nbconvert", "--to", "html",
                        "--template", "basic", a.ipynb, "--output-dir", tmp,
                        "--output", "ders"], check=True)
        html = Path(tmp, "ders.html").read_text(encoding="utf-8")

    figdir = root / "assets" / "lessons" / a.slug
    figdir.mkdir(parents=True, exist_ok=True)
    for old in figdir.glob("fig-*.png"):
        old.unlink()

    sayac = [0]

    def kaydet(m):
        sayac[0] += 1
        ad = f"fig-{sayac[0]:02d}.png"
        (figdir / ad).write_bytes(base64.b64decode(m.group(1)))
        return f'src="/assets/lessons/{a.slug}/{ad}" loading="lazy" data-fig="{sayac[0]}"'

    html = re.sub(r'src="data:image/png;base64,([^"]+)"', kaydet, html)
    html = re.sub(r'<a class="anchor-link"[^>]*>.*?</a>', "", html)
    sekil = "Şekil" if a.lang == "tr" else "Figure"
    html = re.sub(r'alt="No description has been provided for this image" (src="[^"]+" loading="lazy" data-fig="(\d+)")',
                  lambda m: f'alt="{sekil} {m.group(2)}" {m.group(1)}', html)

    sayfa_dir = root / ("tr/dersler" if a.lang == "tr" else "lessons")
    sayfa_dir.mkdir(parents=True, exist_ok=True)
    perma = f"/tr/dersler/{a.slug}/" if a.lang == "tr" else f"/lessons/{a.slug}/"
    front = (f"---\nlayout: lesson\ntitle: \"{a.title}\"\npermalink: {perma}\n"
             f"track: {a.track}\nlesson_n: {a.n}\nnotebook: \"{a.notebook}\"\n---\n")
    (sayfa_dir / f"{a.slug}.html").write_text(
        front + "{% raw %}\n" + html + "\n{% endraw %}\n", encoding="utf-8")
    print(f"Sayfa: {sayfa_dir / (a.slug + '.html')}  ·  {sayac[0]} grafik -> {figdir}")


if __name__ == "__main__":
    main()
