# Auto-generated. Do not edit manually.
from typing import Any

from boto3_errors._base import Boto3Error


class BackupExternalError(Boto3Error):
    _SERVICE = "backup-external"


class AccessDeniedException(BackupExternalError):
    """The request was denied because you do not have permission to perform the requested
    operation.
    """

    _ERROR_CODE = "AccessDeniedException"


class ConflictException(BackupExternalError):
    """The request conflicts with the current state of the specified resource."""
    _ERROR_CODE = "ConflictException"


class InternalServerException(BackupExternalError):
    """The request failed because of an internal server error."""
    _ERROR_CODE = "InternalServerException"


class ResourceNotFoundException(BackupExternalError):
    """The specified resource was not found."""
    _ERROR_CODE = "ResourceNotFoundException"


class ServiceQuotaExceededException(BackupExternalError):
    """The request would exceed a service quota."""
    _ERROR_CODE = "ServiceQuotaExceededException"

    @property
    def resource_id(self) -> str | None:
        """Identifier of the resource the quota is counted within. For a per-account quota,
        the account ID.
        """
        return self.response.get("ResourceId")

    @property
    def resource_type(self) -> str | None:
        """Type of the resource that ResourceId identifies."""
        return self.response.get("ResourceType")

    @property
    def service_code(self) -> str | None:
        """Service code of the originating service."""
        return self.response.get("ServiceCode")


class ThrottlingException(BackupExternalError):
    """The request was denied because the request rate is too high."""
    _ERROR_CODE = "ThrottlingException"


class ValidationException(BackupExternalError):
    """The request contains invalid parameters."""
    _ERROR_CODE = "ValidationException"


EXCEPTIONS: dict[str, type[BackupExternalError]] = {
    "AccessDeniedException": AccessDeniedException,
    "ConflictException": ConflictException,
    "InternalServerException": InternalServerException,
    "ResourceNotFoundException": ResourceNotFoundException,
    "ServiceQuotaExceededException": ServiceQuotaExceededException,
    "ThrottlingException": ThrottlingException,
    "ValidationException": ValidationException,
}
