#!/usr/bin/env python3
"""01 - Sync convert example."""
from ziviola_convert import ZiviolaConvert, AuthenticationError, ValidationError, ZiviolaError

# Zero-config: reads ZIVIOLA_CONVERT_API_KEY from environment
ziviola = ZiviolaConvert()

try:
    result = ziviola.convert("document.docx")
    result.to_file("output.pdf")
    print(f"Saved PDF: {result.filename} ({result.content_length} bytes)")
except AuthenticationError as e:
    print(f"Auth error: {e}")
except ValidationError as e:
    print(f"Validation error: {e}")
except ZiviolaError as e:
    print(f"Error: {e}")
