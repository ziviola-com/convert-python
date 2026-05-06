# ziviola-convert (Python)

Official Python SDK for the [Ziviola](https://ziviola.com) Convert API — convert documents to PDF.

## Requirements

- Python 3.9+

## Installation

```bash
pip install ziviola-convert
```

## Quick Start

```python
from ziviola_convert import ZiviolaConvert

ziviola = ZiviolaConvert()  # reads ZIVIOLA_CONVERT_API_KEY

# Synchronous convert
result = ziviola.convert("document.docx")
result.to_file("output.pdf")
```

## Async Jobs

```python
job = ziviola.create_job()
job.attach_file("doc1.docx").attach_file("doc2.pptx")
handle = job.start()
status = handle.wait()
```

## Webhooks

```python
from ziviola_convert import verify_webhook_signature

verify_webhook_signature(payload, signature, secret)
```

## Environment Variables

| Variable | Description |
|---|---|
| `ZIVIOLA_CONVERT_API_KEY` | Your Ziviola API key |

## License

MIT
