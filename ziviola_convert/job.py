"""Async convert job builder and handle."""
from __future__ import annotations

from pathlib import Path
from typing import Any, Callable, Optional

from ._core.polling import poll
from ._core.transport import Transport
from ._core.upload import presigned_upload


class ConvertJob:
    """Builder for an async conversion job."""

    def __init__(self, transport: Transport, job_id: str) -> None:
        self._transport = transport
        self.job_id = job_id
        self._pending: list[Callable[[], None]] = []

    def attach_file(self, source: str | Path, **options: Any) -> "ConvertJob":
        def _upload() -> None:
            path = Path(source)
            data = path.read_bytes()
            filename = options.get("filename") or path.name
            import mimetypes
            content_type = options.get("content_type") or mimetypes.guess_type(str(path))[0] or "application/octet-stream"
            presigned_upload(
                self._transport,
                f"/api/v1/convert/jobs/{self.job_id}/inputs",
                {"input": {"source": "upload", "contentType": content_type, "filename": filename, **options}},
                data,
                content_type,
                response_field="inputId",
            )

        self._pending.append(_upload)
        return self

    def attach_url(self, url: str, **options: Any) -> "ConvertJob":
        def _post() -> None:
            self._transport.request(
                "POST",
                f"/api/v1/convert/jobs/{self.job_id}/inputs",
                json_body={"input": {"source": "url", "url": url, **options}},
            )

        self._pending.append(_post)
        return self

    def attach_inline(self, content: str, **options: Any) -> "ConvertJob":
        def _post() -> None:
            self._transport.request(
                "POST",
                f"/api/v1/convert/jobs/{self.job_id}/inputs",
                json_body={"input": {"source": "inline", "content": content, **options}},
            )

        self._pending.append(_post)
        return self

    def start(self) -> "ConvertJobHandle":
        for fn in self._pending:
            fn()
        self._transport.request("POST", f"/api/v1/convert/jobs/{self.job_id}/start")
        return ConvertJobHandle(self._transport, self.job_id)


class ConvertJobHandle:
    """Handle for an in-progress or completed conversion job."""

    def __init__(self, transport: Transport, job_id: str) -> None:
        self._transport = transport
        self.job_id = job_id

    def status(self) -> dict:
        return self._transport.request("GET", f"/api/v1/convert/jobs/{self.job_id}")

    def results(self) -> dict:
        return self._transport.request("GET", f"/api/v1/convert/jobs/{self.job_id}/results")

    def wait(
        self,
        *,
        timeout_ms: Optional[int] = None,
        poll_interval_ms: int = 1000,
        on_progress: Optional[Callable[[dict], None]] = None,
    ) -> dict:
        return poll(
            fetch_status=self.status,
            is_terminal=lambda s: s.get("status") in ("completed", "failed", "cancelled"),
            poll_interval_ms=poll_interval_ms,
            timeout_ms=timeout_ms,
            on_progress=on_progress,
            job_id=self.job_id,
            product="convert",
        )

    def cancel(self) -> dict:
        return self._transport.request("POST", f"/api/v1/convert/jobs/{self.job_id}/cancel")

    def delete(self) -> dict:
        return self._transport.request("DELETE", f"/api/v1/convert/jobs/{self.job_id}")
