#!/usr/bin/env python3.10

import sys

if sys.version_info[:2] != (3, 10):
    raise RuntimeError("Use Python 3.10 to run this script.")

from pypdf import PdfReader

pdf = PdfReader("data/tax_data.pdf")

text = ""
for page in pdf.pages:
    text += page.extract_text() +"\n"

print(text[:500])

