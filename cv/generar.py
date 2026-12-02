# -*- coding: utf-8 -*-
"""Currículum académico A4 (Arial, blanco/negro, rojo discreto)."""
from io import BytesIO
from pathlib import Path

from PIL import Image
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parents[1]
OUT = Path(__file__).resolve().parent / "CV-Diego-Medina.pdf"
PHOTO = ROOT / "assets" / "diego-medina.webp"
ARIAL = Path(r"C:\Windows\Fonts\arial.ttf")
ARIAL_BOLD = Path(r"C:\Windows\Fonts\arialbd.ttf")

pdfmetrics.registerFont(TTFont("Arial", str(ARIAL)))
pdfmetrics.registerFont(TTFont("Arial-Bold", str(ARIAL_BOLD)))

BLACK = HexColor("#171717")
GRAY = HexColor("#404040")
RED = HexColor("#B91C1C")
RULE = HexColor("#E5E5E5")
WHITE = HexColor("#FFFFFF")
PAGE_W, PAGE_H = A4
MARGIN = 18 * mm


def wrap(c, text, font, size, max_w):
    words = text.split()
    lines = []
    current = ""
    for word in words:
        trial = (current + " " + word).strip()
        if c.stringWidth(trial, font, size) <= max_w:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines or [""]


def para(c, text, x, y, font, size, max_w, leading, color=BLACK):
    c.setFillColor(color)
    c.setFont(font, size)
    for line in wrap(c, text, font, size, max_w):
        c.drawString(x, y, line)
        y -= leading
    return y


def heading(c, text, x, y, width):
    y -= 2 * mm
    c.setFillColor(RED)
    c.setFont("Arial-Bold", 11)
    c.drawString(x, y, text)
    y -= 3.2 * mm
    c.setStrokeColor(RED)
    c.setLineWidth(0.7)
    c.line(x, y, x + width, y)
    return y - 5 * mm


def photo_reader():
    image = Image.open(PHOTO).convert("RGB")
    buffer = BytesIO()
    image.save(buffer, format="JPEG", quality=90)
    buffer.seek(0)
    return ImageReader(buffer), image.size


def build():
    c = canvas.Canvas(str(OUT), pagesize=A4)
    c.setTitle("Currículum académico — Diego Medina")
    c.setAuthor("Diego Medina")
    c.setSubject("Currículum académico de estudiante")
    c.setFillColor(WHITE)
    c.rect(0, 0, PAGE_W, PAGE_H, fill=1, stroke=0)

    x = MARGIN
    width = PAGE_W - 2 * MARGIN
    y = PAGE_H - MARGIN

    photo, (pw, ph) = photo_reader()
    photo_w = 36 * mm
    photo_h = photo_w * (ph / pw)
    photo_x = PAGE_W - MARGIN - photo_w
    photo_y = y - photo_h
    c.setFillColor(WHITE)
    c.setStrokeColor(RED)
    c.setLineWidth(0.8)
    c.roundRect(photo_x - 0.6 * mm, photo_y - 0.6 * mm, photo_w + 1.2 * mm, photo_h + 1.2 * mm, 2.2 * mm, fill=1, stroke=1)
    c.drawImage(photo, photo_x, photo_y, width=photo_w, height=photo_h, mask="auto")

    text_w = photo_x - x - 8 * mm
    c.setFillColor(RED)
    c.setFont("Arial-Bold", 9)
    c.drawString(x, y - 1 * mm, "CURRÍCULUM ACADÉMICO")
    y -= 9 * mm
    c.setFillColor(BLACK)
    c.setFont("Arial-Bold", 22)
    c.drawString(x, y, "Diego Medina")
    y -= 7.5 * mm
    c.setFont("Arial", 11)
    c.setFillColor(GRAY)
    c.drawString(x, y, "Estudiante de Técnico Superior en Software")
    y -= 5.2 * mm
    c.setFont("Arial", 10)
    c.drawString(x, y, "Instituto Superior Fermosa · Formosa, Argentina")
    y = min(y, photo_y) - 8 * mm

    y = heading(c, "Contacto", x, y, width)
    contact = [
        "Teléfono: 3718600405",
        "Correo: diegoarmamdomedina@gmail.com",
        "GitHub: github.com/diegoarmamdomedina-design",
        "LinkedIn: linkedin.com/in/diego-armamdo-medina-168079213",
        "Formosa, Argentina",
    ]
    c.setFont("Arial", 10)
    c.setFillColor(BLACK)
    for line in contact:
        c.drawString(x, y, line)
        y -= 4.6 * mm
    y -= 1.5 * mm

    y = heading(c, "Perfil", x, y, width)
    perfil = [
        "Soy estudiante de Técnico Superior en Software en el Instituto Superior Fermosa, donde inicié mi formación en 2024.",
        "Durante la carrera fui conociendo distintas áreas del desarrollo de software, desde la programación y las bases de datos hasta la construcción de aplicaciones móviles y la integración de APIs.",
        "He participado en proyectos académicos relacionados con el comercio, la inserción laboral y la pesca en la provincia de Formosa.",
        "Actualmente me interesa profundizar mis conocimientos en C#, .NET MAUI, ASP.NET Core, bases de datos e inteligencia artificial aplicada al desarrollo de software.",
    ]
    for block in perfil:
        y = para(c, block, x, y, "Arial", 9.5, width, 12, BLACK)
        y -= 2.2 * mm

    y = heading(c, "Formación", x, y, width)
    c.setFillColor(BLACK)
    c.setFont("Arial-Bold", 10.5)
    c.drawString(x, y, "Técnico Superior en Software — Instituto Superior Fermosa")
    y -= 5 * mm
    y = para(
        c,
        "Formación orientada al desarrollo de software, programación, bases de datos y construcción de proyectos tecnológicos.",
        x,
        y,
        "Arial",
        9.5,
        width,
        12,
        GRAY,
    )
    y -= 1.5 * mm
    c.setFont("Arial", 9.5)
    c.setFillColor(GRAY)
    c.drawString(x, y, "Ingreso 2024 · Fin estimado 2026 · En curso")
    y -= 7 * mm

    y = heading(c, "Trabajos prácticos de la carrera", x, y, width)
    proyectos = [
        "REPAN — app para vender productos de panadería (C#, .NET MAUI, ASP.NET Core, SQL Server).",
        "Red de Empleo Joven Formosa — red para egresados técnicos (C#, .NET MAUI, ASP.NET Core, SQL Server).",
        "Pesca Formosa — app de pesca, naturaleza y turismo (PHP, React Native, MariaDB).",
    ]
    for block in proyectos:
        y = para(c, block, x, y, "Arial", 9.5, width, 12, BLACK)
        y -= 1.8 * mm
    y -= 1.5 * mm

    y = heading(c, "Tecnologías", x, y, width)
    y = para(
        c,
        "Implementado en los trabajos prácticos: C#, .NET MAUI, ASP.NET Core, SQL Server, PHP, React Native, MariaDB.",
        x,
        y,
        "Arial",
        9.5,
        width,
        12,
        BLACK,
    )
    y -= 2 * mm
    y = para(
        c,
        "Actualmente profundizando: C#, .NET MAUI, ASP.NET Core, bases de datos e inteligencia artificial aplicada al desarrollo de software.",
        x,
        y,
        "Arial",
        9.5,
        width,
        12,
        BLACK,
    )
    y -= 3 * mm

    y = heading(c, "Objetivo", x, y, width)
    y = para(
        c,
        "Quiero continuar aprendiendo, fortalecer mis conocimientos técnicos y seguir superándome en el desarrollo de software. Me interesa aplicar lo aprendido durante la carrera, conocer nuevas tecnologías y adquirir experiencia profesional.",
        x,
        y,
        "Arial",
        9.5,
        width,
        12,
        BLACK,
    )
    y -= 8 * mm

    c.setStrokeColor(RULE)
    c.setLineWidth(0.4)
    c.line(x, y, x + width, y)
    y -= 5 * mm
    c.setFillColor(GRAY)
    c.setFont("Arial", 8.5)
    c.drawString(x, y, "Documento académico de estudiante. No describe experiencia laboral.")
    y -= 4 * mm
    c.drawString(x, y, "Diego Medina · 2026")

    c.save()
    return OUT


if __name__ == "__main__":
    path = build()
    print(path)
    print(path.stat().st_size)
