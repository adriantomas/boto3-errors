# Auto-generated. Do not edit manually.
from typing import Any

from boto3_errors._base import Boto3Error


class PartnerCentralAnalyticsError(Boto3Error):
    _SERVICE = "partnercentral-analytics"


class AccessDeniedException(PartnerCentralAnalyticsError):
    """This exception is thrown when the client is not authorized to perform an action"""
    _ERROR_CODE = "AccessDeniedException"


class BadRequestException(PartnerCentralAnalyticsError):
    """This exception is thrown when the request is not formatted correctly."""
    _ERROR_CODE = "BadRequestException"


class ConflictException(PartnerCentralAnalyticsError):
    """An active data subscription with the same dataset, delivery method, and destination
    already exists for the caller.
    """

    _ERROR_CODE = "ConflictException"


class IdempotentParameterMismatchException(PartnerCentralAnalyticsError):
    """The supplied clientToken was used on a prior successful request with different
    parameters.
    """

    _ERROR_CODE = "IdempotentParameterMismatchException"


class InternalServerException(PartnerCentralAnalyticsError):
    """Thrown when an unexpected error occurs while processing the request"""
    _ERROR_CODE = "InternalServerException"


class KmsKeyAccessException(PartnerCentralAnalyticsError):
    """The KMS key is not usable by the delivery principal for the destination bucket.
    Check the key policy.
    """

    _ERROR_CODE = "KmsKeyAccessException"


class ResourceNotFoundException(PartnerCentralAnalyticsError):
    """Thrown when the requested resource does not exist"""
    _ERROR_CODE = "ResourceNotFoundException"


class S3AccessException(PartnerCentralAnalyticsError):
    """The destination S3 bucket is not accessible to the delivery principal. Check the
    bucket policy and ownership.
    """

    _ERROR_CODE = "S3AccessException"


class ServiceQuotaExceededException(PartnerCentralAnalyticsError):
    """Creating the data subscription would exceed the per-dataset subscription quota for
    the caller.
    """

    _ERROR_CODE = "ServiceQuotaExceededException"


class TooManyRequestsException(PartnerCentralAnalyticsError):
    """The request was denied due to request throttling. Reduce your request rate and retry
    with exponential backoff.
    """

    _ERROR_CODE = "TooManyRequestsException"


EXCEPTIONS: dict[str, type[PartnerCentralAnalyticsError]] = {
    "AccessDeniedException": AccessDeniedException,
    "BadRequestException": BadRequestException,
    "ConflictException": ConflictException,
    "IdempotentParameterMismatchException": IdempotentParameterMismatchException,
    "InternalServerException": InternalServerException,
    "KmsKeyAccessException": KmsKeyAccessException,
    "ResourceNotFoundException": ResourceNotFoundException,
    "S3AccessException": S3AccessException,
    "ServiceQuotaExceededException": ServiceQuotaExceededException,
    "TooManyRequestsException": TooManyRequestsException,
}
