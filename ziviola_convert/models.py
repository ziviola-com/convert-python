"""ConvertResult — holds the PDF returned from a conversion."""
from __future__ import annotations

from pathlib import Path
from typing import Optional

import httpx


class ConvertResult:
    def __init__(self, response: httpx.Response, filename: str = "output.pdf") -> None:
        self._data = response.content
        self.content_length: int = len(self._data)
        self.content_type: str = response.headers.get("content-type", "application/pdf")

        cd = response.headers.get("content-disposition", "")
        if cd:
            import re
            m = re.search(r'filename="?([^";\s]+)"?', cd)
            self.filename: str = m.group(1) if m else filename
        else:
            self.filename = filename

    def to_bytes(self) -> bytes:
        return self._data

    def to_file(self, path: str | Path) -> None:
        Path(path).write_bytes(self._data)
