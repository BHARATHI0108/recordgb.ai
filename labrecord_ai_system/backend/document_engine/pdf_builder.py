from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader


def build_pdf(algorithm, variation, diagram_path, output_path):

    pdf_path = "storage/generated_pdfs/generated_record.pdf"

    c = canvas.Canvas(pdf_path, pagesize=letter)

    y = 750

    c.setFont("Helvetica-Bold", 16)
    c.drawString(200, y, "Lab Record")

    y -= 40

    c.setFont("Helvetica", 12)
    c.drawString(50, y, "Algorithm:")

    y -= 20

    for line in algorithm.split("\n"):
        c.drawString(70, y, line)
        y -= 20

    y -= 20

    c.drawString(50, y, "Input Variation:")
    y -= 20

    for key, value in variation.items():
        c.drawString(70, y, f"{key} = {value}")
        y -= 20

    y -= 20

    c.drawString(50, y, "Flowchart:")

    y -= 200

    diagram = ImageReader(diagram_path)
    c.drawImage(diagram, 50, y, width=200, height=150)

    y -= 180

    c.drawString(50, y, "Program Output:")

    y -= 200

    output = ImageReader(output_path)
    c.drawImage(output, 50, y, width=300, height=150)

    c.save()

    return pdf_path