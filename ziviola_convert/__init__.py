"""ziviola-convert — Official Python SDK for the Ziviola Convert API."""

from .client import ZiviolaConvert
from .models import ConvertResult
from .job import ConvertJob, ConvertJobHandle
from ._core.errors import (
    ZiviolaError,
    ApiError,
    AuthenticationError,
    ForbiddenError,
    NotFoundError,
    ValidationError,
    RateLimitError,
    PayloadTooLargeError,
    InternalServerError,
    TimeoutError,
    ConnectionError,
    JobFailedError,
)
from ._core.webhooks.verify import verify_webhook_signature

__all__ = [
    "ZiviolaConvert",
    "ConvertResult",
    "ConvertJob",
    "ConvertJobHandle",
    "ZiviolaError",
    "ApiError",
    "AuthenticationError",
    "ForbiddenError",
    "NotFoundError",
    "ValidationError",
    "RateLimitError",
    "PayloadTooLargeError",
    "InternalServerError",
    "TimeoutError",
    "ConnectionError",
    "JobFailedError",
    "verify_webhook_signature",
]
