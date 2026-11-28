"""Gera um QR code (PNG) para cada produto de produtos.json.

Uso:
    pip install "qrcode[pil]"
    python gerar_qr.py https://seusite.netlify.app
"""
import json
import sys
from pathlib import Path

import qrcode

if len(sys.argv) != 2:
    sys.exit("Uso: python gerar_qr.py https://seu-site.com")

base = sys.argv[1].rstrip("/")
pasta = Path(__file__).parent
produtos = json.loads((pasta / "produtos.json").read_text(encoding="utf-8"))["produtos"]

saida = pasta / "qrs"
saida.mkdir(exist_ok=True)

for slug in produtos:
    url = f"{base}/?p={slug}"
    qrcode.make(url, box_size=12, border=4).save(saida / f"{slug}.png")
    print(f"{slug}: {url} -> qrs/{slug}.png")
