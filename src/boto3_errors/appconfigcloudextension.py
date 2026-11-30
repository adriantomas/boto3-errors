# Auto-generated. Do not edit manually.
from typing import Any

from boto3_errors._base import Boto3Error


class AppConfigCloudExtensionError(Boto3Error):
    _SERVICE = "appconfigcloudextension"


class AccessDeniedException(AppConfigCloudExtensionError):
    """Access was denied. The reason says whether AWS Cloud Extensions couldn't
    authenticate the caller, or a service the Extension calls denied it.
    """

    _ERROR_CODE = "AccessDeniedException"

    @property
    def reason(self) -> str | None:
        """Why access was denied."""
        return self.response.get("reason")


class BadGatewayException(AppConfigCloudExtensionError):
    """No usable answer came back: from the service AWS Cloud Extensions retrieves its
    profile from, from the Extension, or from a service the Extension calls. The reason
    says what to do, such as fixing the profile or role, checking the Extension's
    settings, or using an earlier version of the Extension.
    """

    _ERROR_CODE = "BadGatewayException"

    @property
    def extension(self) -> str | None:
        """The Extension the request is for, when the reason concerns one."""
        return self.response.get("extension")

    @property
    def reason(self) -> str | None:
        """Why no usable answer came back, and so what to fix."""
        return self.response.get("reason")

    @property
    def version(self) -> str | None:
        """The Extension's version, when the reason concerns one."""
        return self.response.get("version")


class InternalServerException(AppConfigCloudExtensionError):
    """An unexpected internal error occurred. Retry the request."""
    _ERROR_CODE = "InternalServerException"


class LoopDetectedException(AppConfigCloudExtensionError):
    """The request is part of a chain of calls that loops back through AWS Cloud
    Extensions.
    """

    _ERROR_CODE = "LoopDetectedException"


class RequestEntityTooLargeException(AppConfigCloudExtensionError):
    """The request body is larger than AWS Cloud Extensions accepts."""
    _ERROR_CODE = "RequestEntityTooLargeException"


class ServiceUnavailableException(AppConfigCloudExtensionError):
    """AWS Cloud Extensions can't serve the request now. Retry it."""
    _ERROR_CODE = "ServiceUnavailableException"

    @property
    def extension(self) -> str | None:
        """The Extension the request is for, when the reason concerns one."""
        return self.response.get("extension")

    @property
    def reason(self) -> str | None:
        """Why the request can't be served now."""
        return self.response.get("reason")


class ThrottlingException(AppConfigCloudExtensionError):
    """The call was throttled. Retry after the time Retry-After gives, when it is set. The
    reason says what throttled it.
    """

    _ERROR_CODE = "ThrottlingException"

    @property
    def extension(self) -> str | None:
        """The Extension the call is for."""
        return self.response.get("extension")

    @property
    def reason(self) -> str | None:
        """What throttled the call."""
        return self.response.get("reason")

    @property
    def retry_after_seconds(self) -> int | None:
        """Not set by AWS SDK clients: AWS Cloud Extensions sends the retry delay, in
        seconds, only in the Retry-After response header.
        """
        return self.response.get("retryAfterSeconds")


class UpgradeRequiredException(AppConfigCloudExtensionError):
    """The Extension needs a newer version of AWS Cloud Extensions. Upgrade it, or use an
    earlier version of the Extension.
    """

    _ERROR_CODE = "UpgradeRequiredException"

    @property
    def extension(self) -> str | None:
        """The Extension the request is for."""
        return self.response.get("extension")

    @property
    def reason(self) -> str | None:
        """What needs the newer version."""
        return self.response.get("reason")

    @property
    def version(self) -> str | None:
        """The Extension's version."""
        return self.response.get("version")


class ValidationException(AppConfigCloudExtensionError):
    """The request does not fit the operation's model. The message describes every failure
    and may change; read reason and errors to act on them.
    """

    _ERROR_CODE = "ValidationException"

    @property
    def errors(self) -> list[Any] | None:
        """The failures, when reason is FIELD_VALIDATION_FAILED. A configuration or flag
        that doesn't exist is a semanticError with problem RESOURCE_NOT_FOUND or
        FLAG_NOT_FOUND.
        """
        return self.response.get("errors")

    @property
    def reason(self) -> str | None:
        """Why the request is invalid."""
        return self.response.get("reason")


EXCEPTIONS: dict[str, type[AppConfigCloudExtensionError]] = {
    "AccessDeniedException": AccessDeniedException,
    "BadGatewayException": BadGatewayException,
    "InternalServerException": InternalServerException,
    "LoopDetectedException": LoopDetectedException,
    "RequestEntityTooLargeException": RequestEntityTooLargeException,
    "ServiceUnavailableException": ServiceUnavailableException,
    "ThrottlingException": ThrottlingException,
    "UpgradeRequiredException": UpgradeRequiredException,
    "ValidationException": ValidationException,
}
