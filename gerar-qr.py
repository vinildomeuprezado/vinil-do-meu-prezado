#!/usr/bin/env python3
"""Gera os dois cartões de QR code do "Vinil do Meu Prezado" para um endereço real.

Uso:
    python3 gerar-qr.py https://seu-endereco-real-do-app/
    python3 gerar-qr.py https://seu-endereco-real-do-app/ ./saida/

O QR atual dos cartões impressos aponta para
https://celebrated-piroshki-4bdf64.netlify.app/ — endereço que NÃO existe
(retorna 404). NÃO use esse endereço. Primeiro publique o conteúdo desta
pasta num endereço HTTPS de verdade e só então rode este script com ele.

Gera dois arquivos na pasta de saída:
    QR_Vinil_do_Meu_Prezado_GRAMOFONE.png   (1600x1900, QR grande com logo)
    QR_Vinil_do_Meu_Prezado_CARTAO_VISITAS.png (1024x1536, cartão com gramofone)

Requer: pip install "qrcode[pil]"
"""
import sys
import os
from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(os.path.abspath(__file__))
LOGO = os.path.join(BASE, "assets", "logo-gramofone-quadrado.png")

GOLD = (216, 179, 106)
GOLD_DIM = (150, 120, 70)
BG = (11, 13, 15)
CREAM = (244, 240, 230)
WHITE = (255, 255, 255)


def font(name, size):
    for path in (
        f"/usr/share/fonts/truetype/dejavu/{name}",
        f"/usr/share/fonts/truetype/liberation/{name}",
    ):
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def centered(draw, y, text, fnt, fill, width):
    w = draw.textlength(text, font=fnt)
    draw.text(((width - w) / 2, y), text, font=fnt, fill=fill)
    return y + fnt.size + 6


def qr_modules(url):
    """Quantidade de módulos do QR (sem borda) para a URL dada."""
    import qrcode
    qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_H)
    qr.add_data(url)
    qr.make(fit=True)
    return qr.modules_count


def make_qr(url, box=22, border=2):
    import qrcode
    qr = qrcode.QRCode(
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=box,
        border=border,
    )
    qr.add_data(url)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white").convert("RGB")
    # Logo no centro (com fundo branco e moldura dourada, como nos originais)
    logo = Image.open(LOGO).convert("RGB")
    side = int(img.width * 0.22)
    logo = logo.resize((side, side), Image.LANCZOS)
    frame = Image.new("RGB", (side + 16, side + 16), WHITE)
    draw = ImageDraw.Draw(frame)
    draw.rectangle([0, 0, side + 15, side + 15], outline=GOLD, width=4)
    frame.paste(logo, (8, 8))
    img.paste(frame, ((img.width - frame.width) // 2, (img.height - frame.height) // 2))
    return img


def card_gramofone(url, out):
    W, H = 1600, 1900
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    d.rectangle([28, 28, W - 28, H - 28], outline=GOLD, width=5)
    d.rectangle([48, 48, W - 48, H - 48], outline=GOLD_DIM, width=2)
    y = 120
    y = centered(d, y, "VINIL DO MEU PREZADO", font("DejaVuSerif-Bold.ttf", 92), GOLD, W)
    y = centered(d, y + 10, "Aponte a câmera para acessar o acervo",
                 font("DejaVuSans.ttf", 44), CREAM, W)
    # QR com tamanho calculado para caber (URL longa = QR maior)
    max_panel = H - 420 - 220
    box = min(24, max(8, max_panel // (qr_modules(url) + 4) - 4))
    qr = make_qr(url, box=box, border=2)
    panel = Image.new("RGB", (qr.width + 120, qr.height + 120), (250, 248, 242))
    pd = ImageDraw.Draw(panel)
    pd.rectangle([4, 4, panel.width - 4, panel.height - 4], outline=GOLD, width=5)
    panel.paste(qr, (60, 60))
    img.paste(panel, ((W - panel.width) // 2, 420))
    y = 420 + panel.height + 60
    centered(d, y, "ACERVO MUSICAL  •  INVENTÁRIO PESSOAL",
             font("DejaVuSerif.ttf", 40), GOLD, W)
    img.save(out)
    return out


def card_visitas(url, out):
    W, H = 1024, 1536
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    d.rectangle([22, 22, W - 22, H - 22], outline=GOLD, width=4)
    d.rectangle([38, 38, W - 38, H - 38], outline=GOLD_DIM, width=2)
    # Gramofone no topo, emoldurado
    logo = Image.open(LOGO).convert("RGB")
    lw, lh = 430, 430
    logo = logo.resize((lw, lh), Image.LANCZOS)
    frame = Image.new("RGB", (lw + 16, lh + 16), (20, 16, 10))
    fd = ImageDraw.Draw(frame)
    fd.rectangle([0, 0, lw + 15, lh + 15], outline=GOLD, width=5)
    frame.paste(logo, (8, 8))
    img.paste(frame, ((W - frame.width) // 2, 70))
    d.text((90, 180), "MÚSICA\nHISTÓRIA\nMEMÓRIAS", font=font("DejaVuSerif.ttf", 30),
           fill=GOLD, align="center", spacing=10)
    d.text((W - 250, 180), "DISCOS\nPESSOAS\nEMOÇÕES", font=font("DejaVuSerif.ttf", 30),
           fill=GOLD, align="center", spacing=10)
    y = 560
    y = centered(d, y, "VINIL DO MEU PREZADO", font("DejaVuSerif-Bold.ttf", 58), GOLD, W)
    y = centered(d, y + 6, "Aponte a câmera para acessar o acervo",
                 font("DejaVuSans.ttf", 28), CREAM, W)
    # QR com tamanho calculado para caber (URL longa = QR maior)
    max_panel = H - 700 - 160
    box = min(16, max(8, max_panel // (qr_modules(url) + 4) - 3))
    qr = make_qr(url, box=box, border=2)
    panel = Image.new("RGB", (qr.width + 80, qr.height + 80), (250, 248, 242))
    pd = ImageDraw.Draw(panel)
    pd.rectangle([3, 3, panel.width - 3, panel.height - 3], outline=GOLD, width=4)
    panel.paste(qr, (40, 40))
    img.paste(panel, ((W - panel.width) // 2, 700))
    fy = 700 + panel.height + 35
    centered(d, fy, "ACERVO MUSICAL  •  INVENTÁRIO PESSOAL",
             font("DejaVuSerif.ttf", 26), GOLD, W)
    centered(d, fy + 45, "BOAS MÚSICAS SEMPRE FAZEM BOA COMPANHIA",
             font("DejaVuSans.ttf", 22), GOLD_DIM, W)
    img.save(out)
    return out


def main():
    if len(sys.argv) < 2 or not sys.argv[1].startswith(("http://", "https://")):
        print("Uso: python3 gerar-qr.py https://endereco-real-do-app/ [pasta-saida]")
        return 2
    url = sys.argv[1].strip()
    if "celebrated-piroshki-4bdf64" in url:
        print("ERRO: esse é o endereço morto (404). Publique o app num endereço real primeiro.")
        return 3
    outdir = sys.argv[2] if len(sys.argv) > 2 else BASE
    os.makedirs(outdir, exist_ok=True)
    if not os.path.exists(LOGO):
        print("ERRO: logo não encontrado em", LOGO)
        return 4
    a = card_gramofone(url, os.path.join(outdir, "QR_Vinil_do_Meu_Prezado_GRAMOFONE.png"))
    b = card_visitas(url, os.path.join(outdir, "QR_Vinil_do_Meu_Prezado_CARTAO_VISITAS.png"))
    print("QR gerado para:", url)
    print(" -", a)
    print(" -", b)
    print("Confira apontando a câmera do celular antes de imprimir.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
