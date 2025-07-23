from docx import Document

# Open a word docx
doc = Document("demo.docx")

# Traverse all paragraph
for paragraph in doc.paragraphs:
    print(paragraph.text)
    if "auto" in paragraph.text:
        new_text = paragraph.text.replace("auto", "automatically")
        paragraph.text = new_text

# Add new paragraph
new_paragraph = doc.add_paragraph()
new_paragraph.add_run("This is new paragraph by Python.").bold = True

# Save as file
doc.save("modified_demo.docx")