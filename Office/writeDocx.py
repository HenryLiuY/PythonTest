from docx import Document

# Create new docx
docx = Document()

# Add head
docx.add_heading("Python auto generating word doc", level = 1).alignment = True


# Add paragraph
docx.add_paragraph("This is first python auto generating doc.")

# Add text with format
p = docx.add_paragraph()
p.add_run("This is for Bold Text").bold = True
p.add_run(" and ")
p.add_run("This is for Italic text").italic = True

docx.save("demo.docx")