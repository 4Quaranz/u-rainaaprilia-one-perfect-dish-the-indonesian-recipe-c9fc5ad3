#!/usr/bin/env python3
"""One Perfect Dish: Rendang Daging Sapi (Minang, Padang).

Prints exactly one concrete Indonesian recipe — the dish, the ingredients
with exact weights, and numbered steps anyone can follow — and writes the
same text to out/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
The gate allows 1-1000 characters, so the recipe is kept compact.
Deterministic: same output on every run. No network, no input.
"""
import os

RECIPE = """RENDANG DAGING SAPI - Minang, 6 porsi, 4 jam. Hidangan Indonesia paling terkenal di dunia.
Bahan: 1 kg daging sapi sengkel, potong 4 cm; 1,5 l santan kental; 500 ml santan encer; 2 serai, geprek; 4 daun jeruk; 2 daun kunyit; 2 asam kandis; 1 sdt garam.
Bumbu halus: 150 g bawang merah; 50 g bawang putih; 100 g cabai merah keriting; 30 g jahe; 40 g lengkuas; 15 g kunyit; 5 kemiri sangrai; 1 sdm ketumbar; 1/2 sdt jintan; 1 sdt lada.
1. Haluskan bumbu dengan 100 ml santan encer. 2. Tumis 5 menit sampai harum dan berminyak. 3. Masukkan serai, daun-daun, asam kandis; aduk 1 menit. 4. Tuang santan; didihkan sambil diaduk supaya tidak pecah. 5. Masukkan daging dan garam; kecilkan api. 6. Masak api kecil 3 jam tanpa tutup, aduk tiap 15 menit. 7. Angkat saat santan habis dan minyak merah keluar: bumbu kering menempel, daging empuk, wangi rempah, gurih santan, pedas hangat. Sajikan hangat dengan nasi putih.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    text = RECIPE.strip("\n") + "\n"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(text, end="")


if __name__ == "__main__":
    main()
