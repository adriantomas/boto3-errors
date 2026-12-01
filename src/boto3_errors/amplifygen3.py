# Auto-generated. Do not edit manually.
from typing import Any

from boto3_errors._base import Boto3Error


class AmplifyGen3Error(Boto3Error):
    _SERVICE = "amplifygen3"


class AccessDeniedException(AmplifyGen3Error):
    """You do not have sufficient permissions to perform this action."""
    _ERROR_CODE = "AccessDeniedException"


class ConflictException(AmplifyGen3Error):
    """The request conflicts with the current state of the resource."""
    _ERROR_CODE = "ConflictException"


class GitConnectionDisconnectedException(AmplifyGen3Error):
    """The Git connection doesn't exist, or the Git provider no longer accepts its access.
    For example, the app was uninstalled or access was revoked. Reconnect the Git
    provider account, and then try again.
    """

    _ERROR_CODE = "GitConnectionDisconnectedException"


class InternalServerException(AmplifyGen3Error):
    """An internal error occurred. Retry the request."""
    _ERROR_CODE = "InternalServerException"

    @property
    def retry_after_seconds(self) -> int | None:
        """The number of seconds to wait before you retry the request."""
        return self.response.get("retryAfterSeconds")


class ResourceNotFoundException(AmplifyGen3Error):
    """The requested resource was not found."""
    _ERROR_CODE = "ResourceNotFoundException"


class RoleNotAssumableException(AmplifyGen3Error):
    """The specified IAM role cannot be assumed. Verify the role and its trust policy, and
    try again.
    """

    _ERROR_CODE = "RoleNotAssumableException"


class ServiceQuotaExceededException(AmplifyGen3Error):
    """The request would exceed a service quota for your account."""
    _ERROR_CODE = "ServiceQuotaExceededException"

    @property
    def quota_code(self) -> str | None:
        """The code of the service quota that was exceeded."""
        return self.response.get("quotaCode")

    @property
    def service_code(self) -> str | None:
        """The code of the service that the quota belongs to."""
        return self.response.get("serviceCode")


class ThrottlingException(AmplifyGen3Error):
    """The request was denied because the request rate exceeds the allowed limit."""
    _ERROR_CODE = "ThrottlingException"

    @property
    def quota_code(self) -> str | None:
        """The code of the service quota that caused the throttling."""
        return self.response.get("quotaCode")

    @property
    def retry_after_seconds(self) -> int | None:
        """The number of seconds to wait before you retry the request."""
        return self.response.get("retryAfterSeconds")

    @property
    def service_code(self) -> str | None:
        """The code of the service that the quota belongs to."""
        return self.response.get("serviceCode")


class ValidationException(AmplifyGen3Error):
    """The request contains invalid parameters or is otherwise malformed."""
    _ERROR_CODE = "ValidationException"


EXCEPTIONS: dict[str, type[AmplifyGen3Error]] = {
    "AccessDeniedException": AccessDeniedException,
    "ConflictException": ConflictException,
    "GitConnectionDisconnectedException": GitConnectionDisconnectedException,
    "InternalServerException": InternalServerException,
    "ResourceNotFoundException": ResourceNotFoundException,
    "RoleNotAssumableException": RoleNotAssumableException,
    "ServiceQuotaExceededException": ServiceQuotaExceededException,
    "ThrottlingException": ThrottlingException,
    "ValidationException": ValidationException,
}
