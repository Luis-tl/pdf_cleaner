import pdfplumber
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter

# Input and output file paths
input_pdf_path = "los-detectives-salvajes-roberto-bolano.pdf"  # Change this to your file
output_pdf_path = "cleaned_output.pdf"

# Extract text, filtering out the unwanted lines
filtered_text = []
with pdfplumber.open(input_pdf_path) as pdf:
    for page in pdf.pages:
        text = page.extract_text()
        if text:
            # Remove lines containing "www.lectulandia.com - Página X"
            lines = text.split("\n")
            clean_lines = [line for line in lines if not line.startswith("www.lectulandia.com - Página")]
            filtered_text.append("\n".join(clean_lines))
        else:
            filtered_text.append("")

# Create a new PDF with the cleaned text
c = canvas.Canvas(output_pdf_path, pagesize=letter)
width, height = letter

for page_text in filtered_text:
    c.setFont("Times-Roman", 12)
    y_position = height - 50  # Start position for writing text

    for line in page_text.split("\n"):
        c.drawString(50, y_position, line)
        y_position -= 15  # Line spacing

        if y_position < 50:  # If near bottom, create a new page
            c.showPage()
            c.setFont("Times-Roman", 12)
            y_position = height - 50

    c.showPage()  # Move to the next page

c.save()

print(f"Cleaned PDF saved as: {output_pdf_path}")
