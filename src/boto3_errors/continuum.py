# Auto-generated. Do not edit manually.
from typing import Any

from boto3_errors._base import Boto3Error


class ContinuumError(Boto3Error):
    _SERVICE = "continuum"


class AccessDeniedException(ContinuumError):
    """You don't have permission to perform this action. Verify that your IAM policy
    includes the required permissions.
    """

    _ERROR_CODE = "AccessDeniedException"


class ConflictException(ContinuumError):
    """The request conflicts with the current state of the resource. Check the state of the
    resource and try again.
    """

    _ERROR_CODE = "ConflictException"


class InternalServerException(ContinuumError):
    """An unexpected error occurred on the server. Try the request again."""
    _ERROR_CODE = "InternalServerException"


class ResourceNotFoundException(ContinuumError):
    """The resource you requested doesn't exist. Check the identifier and try again."""
    _ERROR_CODE = "ResourceNotFoundException"


class ServiceQuotaExceededException(ContinuumError):
    """The request would exceed a service quota. Request a quota increase or reduce your
    usage, then try again.
    """

    _ERROR_CODE = "ServiceQuotaExceededException"

    @property
    def quota_code(self) -> str | None:
        """Code identifying the quota that would be exceeded."""
        return self.response.get("quotaCode")

    @property
    def service_code(self) -> str | None:
        """Code identifying the service that owns the quota."""
        return self.response.get("serviceCode")


class ThrottlingException(ContinuumError):
    """The request was denied due to request throttling."""
    _ERROR_CODE = "ThrottlingException"


class ValidationException(ContinuumError):
    """The request isn't valid. Check the request parameters and try again."""
    _ERROR_CODE = "ValidationException"

    @property
    def field_list(self) -> list[Any] | None:
        """The fields that failed validation, if the failure is about specific fields."""
        return self.response.get("fieldList")


EXCEPTIONS: dict[str, type[ContinuumError]] = {
    "AccessDeniedException": AccessDeniedException,
    "ConflictException": ConflictException,
    "InternalServerException": InternalServerException,
    "ResourceNotFoundException": ResourceNotFoundException,
    "ServiceQuotaExceededException": ServiceQuotaExceededException,
    "ThrottlingException": ThrottlingException,
    "ValidationException": ValidationException,
}
