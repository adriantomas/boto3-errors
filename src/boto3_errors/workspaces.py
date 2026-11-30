# Auto-generated. Do not edit manually.
from typing import Any

from boto3_errors._base import Boto3Error


class WorkSpacesError(Boto3Error):
    _SERVICE = "workspaces"


class AccessDeniedException(WorkSpacesError):
    """The user is not authorized to access a resource."""
    _ERROR_CODE = "AccessDeniedException"


class ApplicationNotSupportedException(WorkSpacesError):
    """The specified application is not supported."""
    _ERROR_CODE = "ApplicationNotSupportedException"


class ComputeNotCompatibleException(WorkSpacesError):
    """The compute type of the WorkSpace is not compatible with the application."""
    _ERROR_CODE = "ComputeNotCompatibleException"


class ConflictException(WorkSpacesError):
    """The request conflicts with the current state of a resource, for example because a
    name is already in use or the resource is still in use. Resolve the conflict, and
    then retry your request.
    """

    _ERROR_CODE = "ConflictException"

    @property
    def resource_id(self) -> str | None:
        """The identifier of the existing resource that the request conflicts with. This
        field is present only when known.
        """
        return self.response.get("ResourceId")


class IncompatibleApplicationsException(WorkSpacesError):
    """The specified application is not compatible with the resource."""
    _ERROR_CODE = "IncompatibleApplicationsException"


class InternalServerException(WorkSpacesError):
    """An unexpected server error occurred. Retry your request."""
    _ERROR_CODE = "InternalServerException"


class InvalidParameterCombinationException(WorkSpacesError):
    """Two or more of the selected parameter values cannot be used together."""
    _ERROR_CODE = "InvalidParameterCombinationException"


class InvalidParameterValuesException(WorkSpacesError):
    """One or more parameter values are not valid."""
    _ERROR_CODE = "InvalidParameterValuesException"


class InvalidResourceStateException(WorkSpacesError):
    """The state of the resource is not valid for this operation."""
    _ERROR_CODE = "InvalidResourceStateException"


class OperatingSystemNotCompatibleException(WorkSpacesError):
    """The operating system of the WorkSpace is not compatible with the application."""
    _ERROR_CODE = "OperatingSystemNotCompatibleException"


class OperationInProgressException(WorkSpacesError):
    """The properties of this WorkSpace are currently being modified. Try again in a
    moment.
    """

    _ERROR_CODE = "OperationInProgressException"


class OperationNotSupportedException(WorkSpacesError):
    """This operation is not supported."""
    _ERROR_CODE = "OperationNotSupportedException"

    @property
    def reason(self) -> str | None:
        """The exception error reason."""
        return self.response.get("reason")


class PolicyApplyFailedException(WorkSpacesError):
    """The service associated the enforced policy, but it couldn't apply it: the WorkSpace
    or its agent rejected it, or the service couldn't deliver it to the WorkSpace. Don't
    retry. Fix the policy and associate it again. To see why, call
    `GetAgenticWorkspaceConfiguration`.
    """

    _ERROR_CODE = "PolicyApplyFailedException"


class ResourceAlreadyExistsException(WorkSpacesError):
    """The specified resource already exists."""
    _ERROR_CODE = "ResourceAlreadyExistsException"


class ResourceAssociatedException(WorkSpacesError):
    """The resource is associated with a directory."""
    _ERROR_CODE = "ResourceAssociatedException"


class ResourceCreationFailedException(WorkSpacesError):
    """The resource could not be created."""
    _ERROR_CODE = "ResourceCreationFailedException"


class ResourceInUseException(WorkSpacesError):
    """The specified resource is currently in use."""
    _ERROR_CODE = "ResourceInUseException"

    @property
    def resource_id(self) -> str | None:
        """The ID of the resource that is in use."""
        return self.response.get("ResourceId")


class ResourceLimitExceededException(WorkSpacesError):
    """Your resource limits have been exceeded."""
    _ERROR_CODE = "ResourceLimitExceededException"


class ResourceNotFoundException(WorkSpacesError):
    """The resource could not be found."""
    _ERROR_CODE = "ResourceNotFoundException"

    @property
    def resource_id(self) -> str | None:
        """The ID of the resource that could not be found."""
        return self.response.get("ResourceId")

    @property
    def resource_type(self) -> str | None:
        """The type of the resource that wasn't found. This field is present only when
        known.
        """
        return self.response.get("ResourceType")


class ResourceUnavailableException(WorkSpacesError):
    """The specified resource is not available."""
    _ERROR_CODE = "ResourceUnavailableException"

    @property
    def resource_id(self) -> str | None:
        """The identifier of the resource that is not available."""
        return self.response.get("ResourceId")


class ServiceQuotaExceededException(WorkSpacesError):
    """The request would exceed a service quota. Request a quota increase or reduce the
    number of resources in your request.
    """

    _ERROR_CODE = "ServiceQuotaExceededException"

    @property
    def quota_code(self) -> str | None:
        """The code of the quota that would be exceeded. This field is present only when
        known.
        """
        return self.response.get("QuotaCode")

    @property
    def resource_id(self) -> str | None:
        """The identifier of the resource whose quota would be exceeded. This field is
        present only when known.
        """
        return self.response.get("ResourceId")

    @property
    def resource_type(self) -> str | None:
        """The type of the resource whose quota would be exceeded. This field is present
        only when known.
        """
        return self.response.get("ResourceType")

    @property
    def service_code(self) -> str | None:
        """The code of the service that owns the quota. This field is present only when
        known.
        """
        return self.response.get("ServiceCode")


class ThrottlingException(WorkSpacesError):
    """The request was throttled. Retry the request with exponential backoff."""
    _ERROR_CODE = "ThrottlingException"


class UnsupportedNetworkConfigurationException(WorkSpacesError):
    """The configuration of this network is not supported for this operation, or your
    network configuration conflicts with the Amazon WorkSpaces management network IP
    range. For more information, see Configure a VPC for Amazon WorkSpaces.
    """

    _ERROR_CODE = "UnsupportedNetworkConfigurationException"


class UnsupportedWorkspaceConfigurationException(WorkSpacesError):
    """The configuration of this WorkSpace is not supported for this operation. For more
    information, see Required Configuration and Service Components for WorkSpaces .
    """

    _ERROR_CODE = "UnsupportedWorkspaceConfigurationException"


class ValidationException(WorkSpacesError):
    """Your request failed validation. Check the error message for the parameter that isn't
    valid.
    """

    _ERROR_CODE = "ValidationException"


class WorkspacesDefaultRoleNotFoundException(WorkSpacesError):
    """The workspaces_DefaultRole role could not be found. If this is the first time you
    are registering a directory, you will need to create the workspaces_DefaultRole role
    before you can register a directory. For more information, see Creating the
    workspaces_DefaultRole Role.
    """

    _ERROR_CODE = "WorkspacesDefaultRoleNotFoundException"


EXCEPTIONS: dict[str, type[WorkSpacesError]] = {
    "AccessDeniedException": AccessDeniedException,
    "ApplicationNotSupportedException": ApplicationNotSupportedException,
    "ComputeNotCompatibleException": ComputeNotCompatibleException,
    "ConflictException": ConflictException,
    "IncompatibleApplicationsException": IncompatibleApplicationsException,
    "InternalServerException": InternalServerException,
    "InvalidParameterCombinationException": InvalidParameterCombinationException,
    "InvalidParameterValuesException": InvalidParameterValuesException,
    "InvalidResourceStateException": InvalidResourceStateException,
    "OperatingSystemNotCompatibleException": OperatingSystemNotCompatibleException,
    "OperationInProgressException": OperationInProgressException,
    "OperationNotSupportedException": OperationNotSupportedException,
    "PolicyApplyFailedException": PolicyApplyFailedException,
    "ResourceAlreadyExistsException": ResourceAlreadyExistsException,
    "ResourceAssociatedException": ResourceAssociatedException,
    "ResourceCreationFailedException": ResourceCreationFailedException,
    "ResourceInUseException": ResourceInUseException,
    "ResourceLimitExceededException": ResourceLimitExceededException,
    "ResourceNotFoundException": ResourceNotFoundException,
    "ResourceUnavailableException": ResourceUnavailableException,
    "ServiceQuotaExceededException": ServiceQuotaExceededException,
    "ThrottlingException": ThrottlingException,
    "UnsupportedNetworkConfigurationException": UnsupportedNetworkConfigurationException,
    "UnsupportedWorkspaceConfigurationException": UnsupportedWorkspaceConfigurationException,
    "ValidationException": ValidationException,
    "WorkspacesDefaultRoleNotFoundException": WorkspacesDefaultRoleNotFoundException,
}
