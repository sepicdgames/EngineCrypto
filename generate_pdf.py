"""Generate a sample PDF report using reportlab.

Usage:
    python generate_pdf.py [output_path]

Default output path is ``output.pdf`` in the current working directory.
"""

from __future__ import annotations

import sys
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)


FONT_CANDIDATES = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "/Library/Fonts/Arial Unicode.ttf",
    "C:/Windows/Fonts/arial.ttf",
]


def _register_cyrillic_font() -> str:
    """Register the first Cyrillic-capable font we can find. Returns its name."""
    for path in FONT_CANDIDATES:
        if Path(path).exists():
            pdfmetrics.registerFont(TTFont("Body", path))
            return "Body"
    # Fallback: reportlab's built-in Helvetica (no Cyrillic).
    return "Helvetica"


def build_pdf(path: str | Path) -> Path:
    path = Path(path)
    font_name = _register_cyrillic_font()

    doc = SimpleDocTemplate(
        str(path),
        pagesize=A4,
        leftMargin=2 * cm,
        rightMargin=2 * cm,
        topMargin=2 * cm,
        bottomMargin=2 * cm,
        title="EngineCrypto report",
        author="EngineCrypto",
    )

    base = getSampleStyleSheet()
    h1 = ParagraphStyle("H1", parent=base["Heading1"], fontName=font_name, fontSize=18, spaceAfter=12)
    body = ParagraphStyle("Body", parent=base["BodyText"], fontName=font_name, fontSize=11, leading=15)

    story = [
        Paragraph("EngineCrypto — пример отчёта", h1),
        Paragraph(
            "Это PDF, сгенерированный на Python через <b>reportlab</b>. "
            "Поддерживает кириллицу, таблицы, многостраничную верстку.",
            body,
        ),
        Spacer(1, 0.5 * cm),
        Table(
            [
                ["#", "Тикер", "Цена, USD"],
                ["1", "BTC", "67 432"],
                ["2", "ETH", "3 521"],
                ["3", "SOL", "172"],
            ],
            colWidths=[1.5 * cm, 4 * cm, 4 * cm],
            style=TableStyle([
                ("FONT", (0, 0), (-1, -1), font_name, 10),
                ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
                ("GRID", (0, 0), (-1, -1), 0.5, colors.black),
                ("ALIGN", (0, 0), (-1, -1), "CENTER"),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.whitesmoke]),
            ]),
        ),
        PageBreak(),
        Paragraph("Вторая страница", h1),
        Paragraph("Здесь могут быть графики, длинный текст, изображения и т.д.", body),
    ]

    doc.build(story)
    return path


def main(argv: list[str]) -> int:
    out = argv[1] if len(argv) > 1 else "output.pdf"
    path = build_pdf(out)
    print(f"OK: {path.resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
