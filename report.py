# #report.py

# def generate_report(results, path="./report.md"):
#     print("at report")
#     with open(path, "w") as f:
#         f.write("# Suspicious Transactions Report\n\n")
#         for r in results:
#             f.write(f"- Transaction {r['id']}: {r['classification']} ({r['explanation']})\n")


import re
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer

def clean_text(text):
    """Remove markdown symbols and tidy spacing."""
    text = re.sub(r'\*\*', '', text)   # remove bold markers
    text = re.sub(r'\*', '', text)     # remove bullets
    text = re.sub(r'[_`]', '', text)   # remove other markdown chars
    text = re.sub(r'\s+', ' ', text)   # normalize whitespace
    return text.strip()

def generate_report(results, path="./report.pdf"):
    print("at report")

    doc = SimpleDocTemplate(path, pagesize=A4)
    styles = getSampleStyleSheet()

    # Add a slightly larger body style for readability
    body_style = ParagraphStyle(
        "Body",
        parent=styles["Normal"],
        fontSize=11,
        leading=14
    )

    elements = []

    # Title
    elements.append(Paragraph("Suspicious Transactions Report", styles["Title"]))
    elements.append(Spacer(1, 20))

    for r in results:
        header = f"Transaction {r['id']}"
        explanation = clean_text(r["explanation"])

        elements.append(Paragraph(header, styles["Heading2"]))
        elements.append(Paragraph(explanation, body_style))
        elements.append(Spacer(1, 15))

    doc.build(elements)
