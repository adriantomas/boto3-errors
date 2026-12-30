# Auto-generated. Do not edit manually.
from typing import Any

from boto3_errors._base import Boto3Error


class KiroAdminError(Boto3Error):
    _SERVICE = "kiro-admin"


class AccessDeniedException(KiroAdminError):
    """You don't have sufficient access to perform this action."""
    _ERROR_CODE = "AccessDeniedException"


class ConflictException(KiroAdminError):
    """The request conflicts with the current state of the resource."""
    _ERROR_CODE = "ConflictException"


class InternalServerException(KiroAdminError):
    """An unexpected error occurred while processing the request."""
    _ERROR_CODE = "InternalServerException"


class ResourceNotFoundException(KiroAdminError):
    """The specified resource doesn't exist."""
    _ERROR_CODE = "ResourceNotFoundException"


class ThrottlingException(KiroAdminError):
    """The request was denied because of request throttling."""
    _ERROR_CODE = "ThrottlingException"


class ValidationException(KiroAdminError):
    """The input fails to satisfy the constraints specified by the service."""
    _ERROR_CODE = "ValidationException"

    @property
    def reason(self) -> str | None:
        """Why the request failed validation."""
        return self.response.get("reason")


EXCEPTIONS: dict[str, type[KiroAdminError]] = {
    "AccessDeniedException": AccessDeniedException,
    "ConflictException": ConflictException,
    "InternalServerException": InternalServerException,
    "ResourceNotFoundException": ResourceNotFoundException,
    "ThrottlingException": ThrottlingException,
    "ValidationException": ValidationException,
}
