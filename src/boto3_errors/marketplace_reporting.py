# Auto-generated. Do not edit manually.
from typing import Any

from boto3_errors._base import Boto3Error


class MarketplaceReportingError(Boto3Error):
    _SERVICE = "marketplace-reporting"


class AccessDeniedException(MarketplaceReportingError):
    """You do not have sufficient access to perform this action."""
    _ERROR_CODE = "AccessDeniedException"


class BadRequestException(MarketplaceReportingError):
    """The request is malformed, or it contains an error such as an invalid parameter.
    Ensure the request has all required parameters.
    """

    _ERROR_CODE = "BadRequestException"


class ConflictException(MarketplaceReportingError):
    """An active data subscription with the same dataset, delivery method, and destination
    already exists for the caller.
    """

    _ERROR_CODE = "ConflictException"


class IdempotentParameterMismatchException(MarketplaceReportingError):
    """The supplied clientToken was used on a prior successful request with different
    parameters.
    """

    _ERROR_CODE = "IdempotentParameterMismatchException"


class InternalServerException(MarketplaceReportingError):
    """The operation failed due to a server error."""
    _ERROR_CODE = "InternalServerException"


class KmsKeyAccessException(MarketplaceReportingError):
    """The KMS key is not usable by the delivery principal for the destination bucket.
    Check the key policy.
    """

    _ERROR_CODE = "KmsKeyAccessException"


class ResourceNotFoundException(MarketplaceReportingError):
    """The requested data subscription does not exist or is not owned by the calling
    account.
    """

    _ERROR_CODE = "ResourceNotFoundException"


class S3AccessException(MarketplaceReportingError):
    """The destination S3 bucket is not accessible to the delivery principal. Check the
    bucket policy and ownership.
    """

    _ERROR_CODE = "S3AccessException"


class ServiceQuotaExceededException(MarketplaceReportingError):
    """Creating the data subscription would exceed the per-dataset subscription quota for
    the caller.
    """

    _ERROR_CODE = "ServiceQuotaExceededException"


class ThrottlingException(MarketplaceReportingError):
    """The request was throttled. Retry with exponential backoff."""
    _ERROR_CODE = "ThrottlingException"


class UnauthorizedException(MarketplaceReportingError):
    """You do not have permission to perform this action."""
    _ERROR_CODE = "UnauthorizedException"


EXCEPTIONS: dict[str, type[MarketplaceReportingError]] = {
    "AccessDeniedException": AccessDeniedException,
    "BadRequestException": BadRequestException,
    "ConflictException": ConflictException,
    "IdempotentParameterMismatchException": IdempotentParameterMismatchException,
    "InternalServerException": InternalServerException,
    "KmsKeyAccessException": KmsKeyAccessException,
    "ResourceNotFoundException": ResourceNotFoundException,
    "S3AccessException": S3AccessException,
    "ServiceQuotaExceededException": ServiceQuotaExceededException,
    "ThrottlingException": ThrottlingException,
    "UnauthorizedException": UnauthorizedException,
}
