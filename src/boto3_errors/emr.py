# Auto-generated. Do not edit manually.
from typing import Any

from boto3_errors._base import Boto3Error


class EMRError(Boto3Error):
    _SERVICE = "emr"


class AccessDeniedException(EMRError):
    """You do not have sufficient permissions to perform this operation."""
    _ERROR_CODE = "AccessDeniedException"


class ConflictException(EMRError):
    """The request conflicts with the current state of the resource."""
    _ERROR_CODE = "ConflictException"


class InternalServerError(EMRError):
    """Indicates that an error occurred while processing the request and that the request
    was not completed.
    """

    _ERROR_CODE = "InternalServerError"


class InternalServerException(EMRError):
    """This exception occurs when there is an internal failure in the Amazon EMR service."""
    _ERROR_CODE = "InternalServerException"


class InvalidRequestException(EMRError):
    """This exception occurs when there is something wrong with user input."""
    _ERROR_CODE = "InvalidRequestException"

    @property
    def error_code(self) -> str | None:
        """The error code associated with the exception."""
        return self.response.get("ErrorCode")


class ThrottlingException(EMRError):
    """The request was denied because of request throttling. Retry the request after a
    delay.
    """

    _ERROR_CODE = "ThrottlingException"


class ValidationException(EMRError):
    """The request failed because an input parameter is not valid."""
    _ERROR_CODE = "ValidationException"


EXCEPTIONS: dict[str, type[EMRError]] = {
    "AccessDeniedException": AccessDeniedException,
    "ConflictException": ConflictException,
    "InternalServerError": InternalServerError,
    "InternalServerException": InternalServerException,
    "InvalidRequestException": InvalidRequestException,
    "ThrottlingException": ThrottlingException,
    "ValidationException": ValidationException,
}
