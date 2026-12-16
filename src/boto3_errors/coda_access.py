# Auto-generated. Do not edit manually.
from typing import Any

from boto3_errors._base import Boto3Error


class CODAAccessError(Boto3Error):
    _SERVICE = "coda-access"


class AccessDeniedException(CODAAccessError):
    """You don't have permission to perform this action."""
    _ERROR_CODE = "AccessDeniedException"


class InternalServerException(CODAAccessError):
    """The request failed because of an unexpected server-side error."""
    _ERROR_CODE = "InternalServerException"


class ThrottlingException(CODAAccessError):
    """The request was rejected because of throttling."""
    _ERROR_CODE = "ThrottlingException"


class ValidationException(CODAAccessError):
    """The request was rejected because the input is not valid."""
    _ERROR_CODE = "ValidationException"


EXCEPTIONS: dict[str, type[CODAAccessError]] = {
    "AccessDeniedException": AccessDeniedException,
    "InternalServerException": InternalServerException,
    "ThrottlingException": ThrottlingException,
    "ValidationException": ValidationException,
}
