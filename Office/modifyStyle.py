import os
from docx import Document

# Define the function that modify the style
def adjust_word_style(filePath):
    doc = Document(filePath)
    for paragraph in doc.paragraphs:
        for run in paragraph.runs:
            run.font.name = "Times New Roman"   # Set the font
            run.font.size = 12  # Set font size
        paragraph.paragraph_format.line_spacing = 1.5   # Set the line distance
        paragraph.paragraph_format.alignment = "Left"

    doc.save(filePath)

# Specify the file path
folder_path = "D:/Test"

# traverse all files in specified path
for file_name in os.listdir(folder_path):
    if file_name.endswith('.docx'):
        file_path = os.path.join(folder_path, file_name)
        adjust_word_style(file_path)
