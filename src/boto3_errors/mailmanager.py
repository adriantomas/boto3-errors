# Auto-generated. Do not edit manually.
from typing import Any

from boto3_errors._base import Boto3Error


class MailManagerError(Boto3Error):
    _SERVICE = "mailmanager"


class AccessDeniedException(MailManagerError):
    """Occurs when a user is denied access to a specific resource or action."""
    _ERROR_CODE = "AccessDeniedException"


class ConflictException(MailManagerError):
    """The request configuration has conflicts. For details, see the accompanying error
    message.
    """

    _ERROR_CODE = "ConflictException"


class ResourceNotFoundException(MailManagerError):
    """Occurs when a requested resource is not found."""
    _ERROR_CODE = "ResourceNotFoundException"


class ServiceQuotaExceededException(MailManagerError):
    """Occurs when an operation exceeds a predefined service quota or limit."""
    _ERROR_CODE = "ServiceQuotaExceededException"


class ThrottlingException(MailManagerError):
    """Occurs when a service's request rate limit is exceeded, resulting in throttling of
    further requests.
    """

    _ERROR_CODE = "ThrottlingException"


class ValidationException(MailManagerError):
    """The request validation has failed. For details, see the accompanying error message."""
    _ERROR_CODE = "ValidationException"

    @property
    def reason(self) -> str | None:
        """The reason that the validation failed. This field is present only when the
        failure has a specific reason. Valid values:

        - `SECRET_NOT_FOUND` – The secret with the specified Amazon Resource Name (ARN)
          does not exist, or it is in a different Region.
        - `CANNOT_ACCESS_SECRET` – The resource policy of the secret does not allow
          access to the secret.
        - `CANNOT_DECRYPT_SECRET` – The KMS key of the secret cannot decrypt the secret.
        - `SECRET_HAS_INCORRECT_FORMAT` – The content of the secret is in a format that
          Amazon SES does not understand.
        """
        return self.response.get("Reason")


EXCEPTIONS: dict[str, type[MailManagerError]] = {
    "AccessDeniedException": AccessDeniedException,
    "ConflictException": ConflictException,
    "ResourceNotFoundException": ResourceNotFoundException,
    "ServiceQuotaExceededException": ServiceQuotaExceededException,
    "ThrottlingException": ThrottlingException,
    "ValidationException": ValidationException,
}
