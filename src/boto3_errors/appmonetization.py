# Auto-generated. Do not edit manually.
from typing import Any

from boto3_errors._base import Boto3Error


class AppMonetizationError(Boto3Error):
    _SERVICE = "appmonetization"


class AccessDeniedException(AppMonetizationError):
    """The caller does not have sufficient permission to perform this action."""
    _ERROR_CODE = "AccessDeniedException"


class ConflictException(AppMonetizationError):
    """The request conflicts with the current state of the resource, such as a duplicate
    identifier or a version mismatch. Retrieve the current state of the resource and
    retry the request.
    """

    _ERROR_CODE = "ConflictException"

    @property
    def resource_id(self) -> str | None:
        """Identifier of the resource in a conflicting state."""
        return self.response.get("resourceId")

    @property
    def resource_type(self) -> str | None:
        """Type of the resource in a conflicting state."""
        return self.response.get("resourceType")


class IdempotencyConflictException(AppMonetizationError):
    """The clientToken was reused with a request that differs from the original request.
    Retry the operation with a new clientToken.
    """

    _ERROR_CODE = "IdempotencyConflictException"


class InternalServerException(AppMonetizationError):
    """An unexpected error occurred while processing the request."""
    _ERROR_CODE = "InternalServerException"

    @property
    def retry_after_seconds(self) -> int | None:
        """Advice to clients on when the call can be safely retried."""
        return self.response.get("retryAfterSeconds")


class InvalidConfigurationException(AppMonetizationError):
    """The requested configuration is not valid."""
    _ERROR_CODE = "InvalidConfigurationException"


class ResourceNotFoundException(AppMonetizationError):
    """The referenced resource does not exist."""
    _ERROR_CODE = "ResourceNotFoundException"

    @property
    def resource_id(self) -> str | None:
        """Identifier of the resource that was not found."""
        return self.response.get("resourceId")

    @property
    def resource_type(self) -> str | None:
        """Type of the resource that was not found (for example, "App" or "Plan")."""
        return self.response.get("resourceType")


class RevisionConflictException(AppMonetizationError):
    """The request's revision does not match the resource's current revision. Retry with
    the current revision.
    """

    _ERROR_CODE = "RevisionConflictException"

    @property
    def current_revision(self) -> int | None:
        """Current revision, so the client can retry without a separate read."""
        return self.response.get("currentRevision")


class ServiceQuotaExceededException(AppMonetizationError):
    """The request would cause a service quota to be exceeded."""
    _ERROR_CODE = "ServiceQuotaExceededException"

    @property
    def quota_code(self) -> str | None:
        """Service Quotas identifier for the exceeded quota."""
        return self.response.get("quotaCode")

    @property
    def resource_id(self) -> str | None:
        """Identifier of the resource affected."""
        return self.response.get("resourceId")

    @property
    def resource_type(self) -> str | None:
        """Type of the resource affected."""
        return self.response.get("resourceType")

    @property
    def service_code(self) -> str | None:
        """Service Quotas identifier for the originating service."""
        return self.response.get("serviceCode")


class ServiceUnavailableException(AppMonetizationError):
    """The service is temporarily unavailable. Retry the request after the time in
    retryAfterSeconds.
    """

    _ERROR_CODE = "ServiceUnavailableException"

    @property
    def retry_after_seconds(self) -> int | None:
        """Advice to clients on when the call can be safely retried."""
        return self.response.get("retryAfterSeconds")


class ThrottlingException(AppMonetizationError):
    """The request was denied due to request throttling."""
    _ERROR_CODE = "ThrottlingException"

    @property
    def quota_code(self) -> str | None:
        """Service Quotas identifier for the throttled quota."""
        return self.response.get("quotaCode")

    @property
    def retry_after_seconds(self) -> int | None:
        """Advice to clients on when the call can be safely retried."""
        return self.response.get("retryAfterSeconds")

    @property
    def service_code(self) -> str | None:
        """Service Quotas identifier for the originating service."""
        return self.response.get("serviceCode")


class ValidationException(AppMonetizationError):
    """The request failed input validation."""
    _ERROR_CODE = "ValidationException"

    @property
    def field_list(self) -> list[Any] | None:
        """The specific input fields that failed validation, when applicable."""
        return self.response.get("fieldList")

    @property
    def reason(self) -> str | None:
        """Machine-readable reason the request failed validation, so callers act without
        parsing the message.
        """
        return self.response.get("reason")


EXCEPTIONS: dict[str, type[AppMonetizationError]] = {
    "AccessDeniedException": AccessDeniedException,
    "ConflictException": ConflictException,
    "IdempotencyConflictException": IdempotencyConflictException,
    "InternalServerException": InternalServerException,
    "InvalidConfigurationException": InvalidConfigurationException,
    "ResourceNotFoundException": ResourceNotFoundException,
    "RevisionConflictException": RevisionConflictException,
    "ServiceQuotaExceededException": ServiceQuotaExceededException,
    "ServiceUnavailableException": ServiceUnavailableException,
    "ThrottlingException": ThrottlingException,
    "ValidationException": ValidationException,
}
