#!/usr/bin/env python3
"""Create a sample PDF for testing"""

try:
    from fpdf import FPDF
except ImportError:
    print("Installing fpdf...")
    import subprocess
    subprocess.check_call(['pip', 'install', 'fpdf'])
    from fpdf import FPDF

# Create PDF
pdf = FPDF()
pdf.add_page()
pdf.set_font("Arial", size=12)

text = """Hello! This is a sample PDF document for testing the PDF to speech converter.

This document contains multiple lines of text that will be converted into speech.

Python is a powerful programming language used for many applications including
text processing, web development, and automation.

Thank you for testing this PDF to speech converter!"""

pdf.multi_cell(0, 10, txt=text)
pdf.output("sample.pdf")

print("Created sample.pdf")
