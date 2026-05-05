import fitz  # PyMuPDF

input_pdf_path = "los-detectives-salvajes-roberto-bolano.pdf"
output_pdf_path = "cleaned_output.pdf"

# Open the PDF
doc = fitz.open(input_pdf_path)

# Process each page
for page in doc:
    text = page.get_text("text")
    lines = text.split("\n")

    # Remove unwanted lines
    clean_lines = [line for line in lines if not line.startswith("www.lectulandia.com - Página")]
    clean_text = "\n".join(clean_lines)

    # Remove previous text and insert the cleaned text back
    page.clean_contents()
    page.insert_text((50, 50), clean_text, fontsize=12)  # You can adjust fontsize as needed

# Save the modified PDF
doc.save(output_pdf_path)
doc.close()

print(f"Cleaned PDF saved as: {output_pdf_path}")
