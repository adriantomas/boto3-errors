# Auto-generated. Do not edit manually.
from typing import Any

from boto3_errors._base import Boto3Error


class CredentialBrokerControlError(Boto3Error):
    _SERVICE = "credentialbroker-control"


class AccessDeniedException(CredentialBrokerControlError):
    """The caller is not authorized to perform the request, or a resource the request
    depends on refused access. `reason` distinguishes a denial by this service from a
    denial reported by a dependency the caller configured, such as a customer-owned
    secret, KMS key, or external identity provider, which usually points at a permission
    or configuration fix outside this API.
    """

    _ERROR_CODE = "AccessDeniedException"

    @property
    def reason(self) -> str | None:
        return self.response.get("reason")


class ConflictException(CredentialBrokerControlError):
    """The request conflicts with the current state of the resource. Nothing was changed.
    Depending on `reason`, the request may succeed if retried once the resource reaches
    a settled state, or it may require different input (for example a name that is not
    already taken).
    """

    _ERROR_CODE = "ConflictException"

    @property
    def reason(self) -> str | None:
        return self.response.get("reason")

    @property
    def resource_id(self) -> str | None:
        """The identifier of the resource the request conflicted with, when the service
        attributes the conflict to a single resource.
        """
        return self.response.get("resourceId")

    @property
    def resource_type(self) -> str | None:
        """The type of the resource named by `resourceId`, when present."""
        return self.response.get("resourceType")


class InternalServerException(CredentialBrokerControlError):
    """The request failed because of an unexpected error in the service. Whether the
    request took effect is undefined, so for a create or update, read the resource back
    before retrying. Retryable: the same request may succeed later.
    """

    _ERROR_CODE = "InternalServerException"

    @property
    def retry_after_seconds(self) -> int | None:
        """The number of seconds to wait before retrying. If this field is absent, retry
        with exponential backoff.
        """
        return self.response.get("retryAfterSeconds")


class ResourceNotFoundException(CredentialBrokerControlError):
    """The requested resource does not exist, or the caller is not permitted to know that
    it exists. A resource that was deleted, or that is still being created, can also be
    reported this way.
    """

    _ERROR_CODE = "ResourceNotFoundException"

    @property
    def resource_id(self) -> str | None:
        """The identifier of the resource that could not be found, echoed from the request."""
        return self.response.get("resourceId")

    @property
    def resource_type(self) -> str | None:
        """The type of the resource named by `resourceId`, when present."""
        return self.response.get("resourceType")


class ServiceQuotaExceededException(CredentialBrokerControlError):
    """The request would exceed a service quota, so it was rejected and nothing was created
    or changed. Delete resources that are no longer needed, or request a quota increase
    in Service Quotas using `serviceCode` and `quotaCode`, then retry.
    """

    _ERROR_CODE = "ServiceQuotaExceededException"

    @property
    def quota_code(self) -> str | None:
        """The Service Quotas requirement that identifies the originating quota."""
        return self.response.get("quotaCode")

    @property
    def resource_id(self) -> str | None:
        """The identifier of the resource whose quota was exceeded, when the quota applies
        to a specific resource rather than the account.
        """
        return self.response.get("resourceId")

    @property
    def resource_type(self) -> str | None:
        """The type of the resource named by `resourceId`, when present."""
        return self.response.get("resourceType")

    @property
    def service_code(self) -> str | None:
        """The Service Quotas requirement that identifies the originating service."""
        return self.response.get("serviceCode")


class ThrottlingException(CredentialBrokerControlError):
    """The request was denied because the caller exceeded a request rate limit. Nothing was
    changed. Retry with exponential backoff, honoring `retryAfterSeconds` when it is
    present.
    """

    _ERROR_CODE = "ThrottlingException"

    @property
    def retry_after_seconds(self) -> int | None:
        """The number of seconds to wait before retrying. If this field is absent, retry
        with exponential backoff.
        """
        return self.response.get("retryAfterSeconds")


class ValidationException(CredentialBrokerControlError):
    """The request is not valid. The request was rejected before any change was made, so it
    is safe to correct the input and retry. Use `reason` to branch in code and `message`
    for the human-readable detail of which field or combination of fields was at fault.
    """

    _ERROR_CODE = "ValidationException"

    @property
    def reason(self) -> str | None:
        return self.response.get("reason")


EXCEPTIONS: dict[str, type[CredentialBrokerControlError]] = {
    "AccessDeniedException": AccessDeniedException,
    "ConflictException": ConflictException,
    "InternalServerException": InternalServerException,
    "ResourceNotFoundException": ResourceNotFoundException,
    "ServiceQuotaExceededException": ServiceQuotaExceededException,
    "ThrottlingException": ThrottlingException,
    "ValidationException": ValidationException,
}
