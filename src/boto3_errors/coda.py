# Auto-generated. Do not edit manually.
from typing import Any

from boto3_errors._base import Boto3Error


class CODAError(Boto3Error):
    _SERVICE = "coda"


class AccessDeniedException(CODAError):
    """You don't have permission to perform this action."""
    _ERROR_CODE = "AccessDeniedException"


class ConflictException(CODAError):
    """The request was rejected because it conflicts with the current state of the
    resource.
    """

    _ERROR_CODE = "ConflictException"

    @property
    def resource_id(self) -> str | None:
        """The ARN of the resource that is in conflict. This member is present only when
        the error identifies a resource.
        """
        return self.response.get("ResourceId")

    @property
    def resource_type(self) -> str | None:
        """The type of the resource that is in conflict. This member is present only when
        the error identifies a resource.
        """
        return self.response.get("ResourceType")


class InternalServerException(CODAError):
    """The request failed because of an unexpected server-side error."""
    _ERROR_CODE = "InternalServerException"


class ResourceNotFoundException(CODAError):
    """The request was rejected because it referenced a resource that does not exist."""
    _ERROR_CODE = "ResourceNotFoundException"

    @property
    def resource_id(self) -> str | None:
        """The ARN of the resource that was not found. This member is present only when the
        error identifies a resource.
        """
        return self.response.get("ResourceId")

    @property
    def resource_type(self) -> str | None:
        """The type of the resource that was not found."""
        return self.response.get("ResourceType")


class ServiceQuotaExceededException(CODAError):
    """The request was rejected because it would exceed a service quota."""
    _ERROR_CODE = "ServiceQuotaExceededException"

    @property
    def quota_code(self) -> str | None:
        """The Service Quotas quota code of the quota that was exceeded."""
        return self.response.get("QuotaCode")

    @property
    def resource_type(self) -> str | None:
        """The type of the resource that the quota limits."""
        return self.response.get("ResourceType")

    @property
    def service_code(self) -> str | None:
        """The service code of the quota."""
        return self.response.get("ServiceCode")


class ThrottlingException(CODAError):
    """The request was rejected because of throttling."""
    _ERROR_CODE = "ThrottlingException"


class ValidationException(CODAError):
    """The request was rejected because the input is not valid."""
    _ERROR_CODE = "ValidationException"


EXCEPTIONS: dict[str, type[CODAError]] = {
    "AccessDeniedException": AccessDeniedException,
    "ConflictException": ConflictException,
    "InternalServerException": InternalServerException,
    "ResourceNotFoundException": ResourceNotFoundException,
    "ServiceQuotaExceededException": ServiceQuotaExceededException,
    "ThrottlingException": ThrottlingException,
    "ValidationException": ValidationException,
}
