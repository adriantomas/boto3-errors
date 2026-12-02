# Auto-generated. Do not edit manually.
from typing import Any

from boto3_errors._base import Boto3Error


class ContextError(Boto3Error):
    _SERVICE = "context"


class AccessDeniedException(ContextError):
    """You don't have sufficient access to perform this operation. Verify that you have
    permission to perform the operation on the resource.
    """

    _ERROR_CODE = "AccessDeniedException"


class ConflictException(ContextError):
    """The request conflicts with the current state of the resource. Check the resource's
    current state before you retry the request.
    """

    _ERROR_CODE = "ConflictException"

    @property
    def resource_id(self) -> str | None:
        """The ID of the resource that caused the conflict. When several resources caused
        it, a comma-separated list of their IDs.
        """
        return self.response.get("resourceId")

    @property
    def resource_type(self) -> str | None:
        """The type of the resource that caused the conflict.

        Valid values:

        - `agent-context` - An agent context.
        - `connection` - A connection.
        - `curation-policy` - A curation policy.
        - `evaluation` - Reserved for future use.
        - `ontology` - An ontology.
        - `ontology-induction` - An ontology induction.
        - `resource-policy` - A resource-based policy.
        """
        return self.response.get("resourceType")


class InternalServerException(ContextError):
    """The request failed because of an internal error. Retry the request."""
    _ERROR_CODE = "InternalServerException"


class ResourceNotFoundException(ContextError):
    """The specified resource was not found. Check that the ID is correct and that the
    resource exists in your account and Region.
    """

    _ERROR_CODE = "ResourceNotFoundException"

    @property
    def resource_id(self) -> str | None:
        """The ID of the resource that was not found."""
        return self.response.get("resourceId")

    @property
    def resource_type(self) -> str | None:
        """The type of the resource that wasn't found.

        Valid values:

        - `agent-context` - An agent context.
        - `connection` - A connection.
        - `curation-policy` - A curation policy.
        - `evaluation` - Reserved for future use.
        - `ontology` - An ontology.
        - `ontology-induction` - An ontology induction.
        - `resource-policy` - A resource-based policy.
        """
        return self.response.get("resourceType")


class ServiceQuotaExceededException(ContextError):
    """The request would exceed a service quota. Check the quota that `quotaCode` names,
    reduce your usage, and then retry the request.
    """

    _ERROR_CODE = "ServiceQuotaExceededException"

    @property
    def quota_code(self) -> str | None:
        """The code of the quota that the request would exceed."""
        return self.response.get("quotaCode")

    @property
    def resource_id(self) -> str | None:
        """The ID of the resource that the quota applies to."""
        return self.response.get("resourceId")

    @property
    def resource_type(self) -> str | None:
        """The type of the resource that the quota applies to.

        Valid values:

        - `agent-context` - An agent context.
        - `connection` - A connection.
        - `curation-policy` - A curation policy.
        - `evaluation` - Reserved for future use.
        - `ontology` - An ontology.
        - `ontology-induction` - An ontology induction.
        - `resource-policy` - A resource-based policy.
        """
        return self.response.get("resourceType")

    @property
    def service_code(self) -> str | None:
        """The code of the service that owns the quota."""
        return self.response.get("serviceCode")


class ThrottlingException(ContextError):
    """The request was denied because it exceeded a request rate quota. Wait, then retry
    the request.
    """

    _ERROR_CODE = "ThrottlingException"

    @property
    def quota_code(self) -> str | None:
        """The code of the quota that throttled the request."""
        return self.response.get("quotaCode")

    @property
    def retry_after_seconds(self) -> int | None:
        """The number of seconds to wait before you retry the request, if AWS Context
        provides one.
        """
        return self.response.get("retryAfterSeconds")

    @property
    def service_code(self) -> str | None:
        """The code of the service whose quota throttled the request."""
        return self.response.get("serviceCode")


class ValidationException(ContextError):
    """The input fails to satisfy the constraints of the operation. Correct the input
    before you retry the request.
    """

    _ERROR_CODE = "ValidationException"

    @property
    def field_list(self) -> list[Any] | None:
        """The fields that failed validation, each with a message that describes why."""
        return self.response.get("fieldList")

    @property
    def reason(self) -> str | None:
        """The reason that the input failed validation. Valid values:

        - `unknownOperation` - The operation isn't recognized.
        - `cannotParse` - The request couldn't be parsed.
        - `fieldValidationFailed` - One or more fields failed validation. `fieldList`
          describes them.
        - `other` - Another reason. `message` describes it.
        """
        return self.response.get("reason")


EXCEPTIONS: dict[str, type[ContextError]] = {
    "AccessDeniedException": AccessDeniedException,
    "ConflictException": ConflictException,
    "InternalServerException": InternalServerException,
    "ResourceNotFoundException": ResourceNotFoundException,
    "ServiceQuotaExceededException": ServiceQuotaExceededException,
    "ThrottlingException": ThrottlingException,
    "ValidationException": ValidationException,
}
