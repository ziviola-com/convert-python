"""Main client for the Ziviola Convert API."""
from __future__ import annotations

import mimetypes
from pathlib import Path
from typing import Any, BinaryIO, Optional, Union

from ._core.auth import Auth
from ._core.transport import Transport
from ._core.usage import fetch_usage
from ._core.webhooks.client import WebhooksClient
from .job import ConvertJob, ConvertJobHandle
from .models import ConvertResult


class ZiviolaConvert:
    """
    Main entry point for the Ziviola Convert API.

    Example::

        ziviola = ZiviolaConvert()  # reads ZIVIOLA_CONVERT_API_KEY
        result = ziviola.convert("document.docx")
        result.to_file("output.pdf")
    """

    def __init__(
        self,
        *,
        api_key: Optional[str] = None,
        access_token: Optional[str] = None,
        base_url: str = "https://api.ziviola.com",
        timeout: float = 30.0,
        debug: bool = False,
    ) -> None:
        auth = Auth.from_options(api_key=api_key, access_token=access_token, env_var="ZIVIOLA_CONVERT_API_KEY")
        self._transport = Transport(
            auth,
            base_url=base_url,
            timeout=timeout,
            user_agent="ziviola-convert-python/0.1.0",
            debug=debug,
        )
        self.webhooks = WebhooksClient(self._transport, "convert")

    def convert(
        self,
        source: Union[str, Path, BinaryIO],
        *,
        output_format: str = "pdf",
        pdf_options: Optional[dict] = None,
        **_: Any,
    ) -> ConvertResult:
        """Synchronously convert a document to PDF."""
        if isinstance(source, (str, Path)):
            path = Path(source)
            data = path.read_bytes()
            filename = path.name
            content_type = mimetypes.guess_type(str(path))[0] or "application/octet-stream"
        else:
            data = source.read()
            filename = getattr(source, "name", "upload")
            content_type = "application/octet-stream"

        files: dict[str, Any] = {
            "file": (filename, data, content_type),
        }
        if pdf_options:
            import json
            files["pdfOptions"] = (None, json.dumps(pdf_options), "application/json")

        response = self._transport.request("POST", "/api/v1/convert/pdf", files=files, raw=True)
        return ConvertResult(response)

    def create_job(self, **options: Any) -> ConvertJob:
        """Create a new async conversion job."""
        resp = self._transport.request("POST", "/api/v1/convert/jobs", json_body=options or None)
        job_id = str(resp.get("id") or resp.get("jobId") or "")
        return ConvertJob(self._transport, job_id)

    def job(self, job_id: str) -> ConvertJobHandle:
        """Get a handle to an existing job."""
        return ConvertJobHandle(self._transport, job_id)

    def usage(self) -> dict:
        """Get current API usage."""
        return fetch_usage(self._transport)
