# Auto-generated. Do not edit manually.
from typing import Any

from boto3_errors._base import Boto3Error


class AssuranceError(Boto3Error):
    _SERVICE = "assurance"


class AccessDeniedException(AssuranceError):
    """You do not have sufficient access to perform this action. This error occurs when the
    request is unauthenticated, or is authenticated but lacks permission to invoke the
    operation.
    """

    _ERROR_CODE = "AccessDeniedException"


class ConflictException(AssuranceError):
    """A conflict occurred (for example, resource already exists)."""
    _ERROR_CODE = "ConflictException"


class IntegrityException(AssuranceError):
    """The evidence item failed integrity verification. The evidence content might have
    been modified or the version might no longer be available. Verify the evidence item
    and try your request again.
    """

    _ERROR_CODE = "IntegrityException"


class InternalServerException(AssuranceError):
    """An internal server error occurred."""
    _ERROR_CODE = "InternalServerException"


class ResourceNotFoundException(AssuranceError):
    """The requested resource was not found."""
    _ERROR_CODE = "ResourceNotFoundException"


class ServiceQuotaExceededException(AssuranceError):
    """The request would exceed a service quota."""
    _ERROR_CODE = "ServiceQuotaExceededException"


class ThrottlingException(AssuranceError):
    """The request was throttled."""
    _ERROR_CODE = "ThrottlingException"


class ValidationException(AssuranceError):
    """The request failed validation."""
    _ERROR_CODE = "ValidationException"


EXCEPTIONS: dict[str, type[AssuranceError]] = {
    "AccessDeniedException": AccessDeniedException,
    "ConflictException": ConflictException,
    "IntegrityException": IntegrityException,
    "InternalServerException": InternalServerException,
    "ResourceNotFoundException": ResourceNotFoundException,
    "ServiceQuotaExceededException": ServiceQuotaExceededException,
    "ThrottlingException": ThrottlingException,
    "ValidationException": ValidationException,
}
