#!/usr/bin/env python3
"""02 - Async convert example."""
from ziviola_convert import ZiviolaConvert, JobFailedError, TimeoutError

ziviola = ZiviolaConvert()

job = ziviola.create_job()
handle = job.attach_file("doc1.docx").attach_file("doc2.pptx").start()
print(f"Job started: {handle.job_id}")

try:
    status = handle.wait(
        timeout_ms=120_000,
        on_progress=lambda s: print(f"Status: {s['status']}"),
    )
    results = handle.results()
    for f in results.get("files", []):
        print(f"Output: {f['filename']} → {f['downloadUrl']}")
except JobFailedError as e:
    print(f"Job failed: {e.error_message}")
except TimeoutError:
    print("Timed out")
