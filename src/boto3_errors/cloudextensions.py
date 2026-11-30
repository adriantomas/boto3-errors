# Auto-generated. Do not edit manually.
from typing import Any

from boto3_errors._base import Boto3Error


class CloudExtensionsError(Boto3Error):
    _SERVICE = "cloudextensions"


class AccessDeniedException(CloudExtensionsError):
    """The caller does not have permission to perform the operation."""
    _ERROR_CODE = "AccessDeniedException"


class ConflictException(CloudExtensionsError):
    """The request conflicts with the current state of the resource."""
    _ERROR_CODE = "ConflictException"

    @property
    def conflict(self) -> dict[str, Any] | None:
        """The details of the conflict."""
        return self.response.get("conflict")


class InternalServerException(CloudExtensionsError):
    """The service couldn't process the request because of an internal error. Retry with
    capped exponential backoff and jitter.
    """

    _ERROR_CODE = "InternalServerException"

    @property
    def retry_after_seconds(self) -> int | None:
        """When present, the number of seconds to wait before retrying, from the Retry-
        After header.
        """
        return self.response.get("retryAfterSeconds")


class ResourceNotFoundException(CloudExtensionsError):
    """The specified resource does not exist or the caller does not have permission to
    access it.
    """

    _ERROR_CODE = "ResourceNotFoundException"

    @property
    def identifier(self) -> str | None:
        """The identifier that was used in the lookup."""
        return self.response.get("identifier")

    @property
    def resource_type(self) -> str | None:
        """The type of resource that was not found."""
        return self.response.get("resourceType")


class ServiceQuotaExceededException(CloudExtensionsError):
    """The request would exceed a service quota for the account."""
    _ERROR_CODE = "ServiceQuotaExceededException"

    @property
    def quota_code(self) -> str | None:
        """The quota code that would be exceeded."""
        return self.response.get("quotaCode")

    @property
    def resource_id(self) -> str | None:
        """The identifier of the resource whose quota would be exceeded."""
        return self.response.get("resourceId")

    @property
    def resource_type(self) -> str | None:
        """The type of resource whose quota would be exceeded, such as the account that
        holds a set of profiles.
        """
        return self.response.get("resourceType")

    @property
    def service_code(self) -> str | None:
        """The service code for quota lookup."""
        return self.response.get("serviceCode")


class ThrottlingException(CloudExtensionsError):
    """The request rate exceeded a limit. Retry with capped exponential backoff and jitter."""
    _ERROR_CODE = "ThrottlingException"

    @property
    def retry_after_seconds(self) -> int | None:
        """When present, the number of seconds to wait before retrying, from the Retry-
        After header.
        """
        return self.response.get("retryAfterSeconds")


class ValidationException(CloudExtensionsError):
    """The request was malformed or contained invalid parameter values."""
    _ERROR_CODE = "ValidationException"

    @property
    def errors(self) -> list[Any] | None:
        """A list of specific field-level validation errors, when available."""
        return self.response.get("errors")

    @property
    def reason(self) -> str | None:
        """A machine-readable classification of the validation failure."""
        return self.response.get("reason")


EXCEPTIONS: dict[str, type[CloudExtensionsError]] = {
    "AccessDeniedException": AccessDeniedException,
    "ConflictException": ConflictException,
    "InternalServerException": InternalServerException,
    "ResourceNotFoundException": ResourceNotFoundException,
    "ServiceQuotaExceededException": ServiceQuotaExceededException,
    "ThrottlingException": ThrottlingException,
    "ValidationException": ValidationException,
}
