# Auto-generated. Do not edit manually.
from typing import Any

from boto3_errors._base import Boto3Error


class StartupsError(Boto3Error):
    _SERVICE = "startups"


class AccessDeniedException(StartupsError):
    """The calling identity has insufficient permission to perform this action."""
    _ERROR_CODE = "AccessDeniedException"


class InternalServerException(StartupsError):
    """An internal service error occurred."""
    _ERROR_CODE = "InternalServerException"

    @property
    def retry_after_seconds(self) -> int | None:
        """The recommended number of seconds to wait before retrying"""
        return self.response.get("retryAfterSeconds")


class ThrottlingException(StartupsError):
    """The request was throttled and should be retried."""
    _ERROR_CODE = "ThrottlingException"

    @property
    def retry_after_seconds(self) -> int | None:
        """The recommended number of seconds to wait before retrying"""
        return self.response.get("retryAfterSeconds")


EXCEPTIONS: dict[str, type[StartupsError]] = {
    "AccessDeniedException": AccessDeniedException,
    "InternalServerException": InternalServerException,
    "ThrottlingException": ThrottlingException,
}
