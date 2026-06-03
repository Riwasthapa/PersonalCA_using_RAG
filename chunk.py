#!/usr/bin/env python3.10

import sys

if sys.version_info[:2] != (3, 10):
    raise RuntimeError("Use Python 3.10 to run this script.")

from pypdf import PdfReader

pdf = PdfReader("data/tax_data.pdf")
text = ""
for page in pdf.pages:
    text += page.extract_text() + "\n"

chunk_size = 500

chunks = [
    text[i:i + chunk_size]
    for i in range(0, len(text), chunk_size)
]

print(f"Total chunks: {len(chunks)}")

print(chunks[0])
