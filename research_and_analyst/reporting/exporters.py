from pathlib import Path

OUTPUT_DIR = Path("generated_report")
OUTPUT_DIR.mkdir(exist_ok=True)


def export_markdown(report, run_id):

    path = OUTPUT_DIR / f"{run_id}.md"

    path.write_text(report, encoding="utf-8")

    return path

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)
from reportlab.lib.styles import getSampleStyleSheet
from xml.sax.saxutils import escape


def export_pdf(report, run_id):

    path = OUTPUT_DIR / f"{run_id}.pdf"

    doc = SimpleDocTemplate(str(path))
    styles = getSampleStyleSheet()

    elements = []

    for line in report.splitlines():

        if line.startswith("#"):
            elements.append(
                Paragraph(
                    escape(line.lstrip("#").strip()),
                    styles["Heading2"]
                )
            )

        elif line.strip():
            elements.append(
                Paragraph(
                    escape(line),
                    styles["Normal"]
                )
            )

        elements.append(Spacer(1, 8))

    doc.build(elements)

    return path

from docx import Document

def export_docx(report, run_id):

    path = OUTPUT_DIR / f"{run_id}.docx"

    document = Document()

    for line in report.splitlines():

        if line.startswith("#"):
            document.add_heading(
                line.lstrip("#").strip(),
                level=2
            )

        elif line.strip():
            document.add_paragraph(line)

    document.save(str(path))

    return path


def export_report(report, run_id, format):

    exporters = {
        "md": export_markdown,
        "pdf": export_pdf,
        "docx": export_docx
    }

    if format not in exporters:
        raise ValueError("Unsupported format")

    return exporters[format](report, run_id)


