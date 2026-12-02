# Auto-generated. Do not edit manually.
from typing import Any

from boto3_errors._base import Boto3Error


class STSError(Boto3Error):
    _SERVICE = "sts"


class ExpiredTokenException(STSError):
    """The web identity token that was passed is expired or is not valid. Get a new
    identity token from the identity provider and then retry the request.
    """

    _ERROR_CODE = "ExpiredTokenException"


class ExpiredTradeInTokenException(STSError):
    """The trade-in token provided in the request has expired and can no longer be
    exchanged for credentials. Request a new token and retry the operation.
    """

    _ERROR_CODE = "ExpiredTradeInTokenException"


class IDPCommunicationErrorException(STSError):
    """The request could not be fulfilled because the identity provider (IDP) that was
    asked to verify the incoming identity token could not be reached. This is often a
    transient error caused by network conditions. Retry the request a limited number of
    times so that you don't exceed the request rate. If the error persists, the identity
    provider might be down or not responding.
    """

    _ERROR_CODE = "IDPCommunicationError"


class IDPRejectedClaimException(STSError):
    """The identity provider (IdP) reported that authentication failed. This might be
    because the claim is invalid.

    If this error is returned for the `AssumeRoleWithWebIdentity` operation, it can also
    mean that the claim has expired or has been explicitly revoked.
    """

    _ERROR_CODE = "IDPRejectedClaim"


class InsufficientSessionLifetimeException(STSError):
    """The request was rejected because the requested `DurationSeconds` is greater than the
    remaining lifetime of the calling session. `GetScopedCredentials` cannot extend a
    session beyond its original expiration. Request a duration that is less than or
    equal to the calling session's remaining lifetime, or omit `DurationSeconds` to
    inherit it.
    """

    _ERROR_CODE = "InsufficientSessionLifetime"


class InvalidAttestationDocumentException(STSError):
    """Amazon Web Services STS can't use the attestation document in the request. The
    `reason` member says why. Correct the attestation document and then retry the
    request.
    """

    _ERROR_CODE = "InvalidAttestationDocument"

    @property
    def reason(self) -> str | None:
        """Why Amazon Web Services STS can't use the attestation document. The value is one
        of the following:

        - `providerNotFound` – Amazon Web Services STS has no attestation rules for the
          calling service, so the calling service can't attest workloads.
        - `cannotParse` – The document is empty or isn't a single JSON object.
        - `tooLarge` – The document is longer than 2,048 characters. This reason is also
          returned when the context assertion built from the document is too large to
          pass to `AssumeRole`.
        - `invalidKey` – A key isn't in a valid format.
        - `unexpectedAttestation` – The document contains a key that the calling service
          can't attest.
        - `invalidValue` – The document has no keys, or a value is empty, isn't of the
          type that the key expects, or contains characters that aren't allowed.
        - `duplicateKey` – Two keys are the same when you ignore case. This reason is
          also returned when the document repeats a key that the workload identity
          template uses.
        - `unresolvedTemplateVariable` – The workload identity template uses an attested
          value that the document doesn't contain.
        """
        return self.response.get("reason")


class InvalidAuthorizationMessageException(STSError):
    """The error returned if the message passed to `DecodeAuthorizationMessage` was
    invalid. This can happen if the token contains invalid characters, such as line
    breaks, or if the message has expired.
    """

    _ERROR_CODE = "InvalidAuthorizationMessageException"


class InvalidContextAssertionException(STSError):
    """The request was rejected because the context assertion that was provided is invalid.
    This can happen if the context assertion supplied in the `ProvidedContexts`
    parameter is malformed, has expired, or does not match a trusted context provider.
    """

    _ERROR_CODE = "InvalidContextAssertion"


class InvalidIdentityTokenException(STSError):
    """The web identity token that was passed could not be validated by Amazon Web
    Services. Get a new identity token from the identity provider and then retry the
    request.
    """

    _ERROR_CODE = "InvalidIdentityToken"


class InvalidSubjectCredentialsException(STSError):
    """The request was rejected because the session used to call `GetScopedCredentials` is
    not a valid session. The calling session's credentials could not be validated or
    resolved.
    """

    _ERROR_CODE = "InvalidSubjectCredentials"


class InvalidWorkloadIdentityConfigurationException(STSError):
    """Amazon Web Services STS can't issue a workload identity context because the workload
    identity template or workload identity provider has a configuration that Amazon Web
    Services STS can't use, or that doesn't work with the values in the request. The
    `reason` member says why. Ask the administrator of the resource to correct it, and
    then retry the request.
    """

    _ERROR_CODE = "InvalidWorkloadIdentityConfiguration"

    @property
    def reason(self) -> str | None:
        """Why Amazon Web Services STS can't issue the context. The value is one of the
        following:

        - `unrenderableTemplate` – Amazon Web Services STS can't build a valid workload
          identifier. For example, the template uses a condition key that isn't
          available for the request or that has more than one value, a value isn't a
          valid path segment, or the domain of the workload identity provider isn't a
          valid trust domain.
        - `identifierTooLarge` – The workload identifier is longer than 256 characters.
        - `caseOnlyDuplicateTagKeys` – The template has tag keys that differ only in
          case.
        - `unsupportedTagKeyCharacters` – A tag key on the template contains a character
          that Amazon Web Services STS doesn't support.
        """
        return self.response.get("reason")


class JWTPayloadSizeExceededException(STSError):
    """The requested token payload size exceeds the maximum allowed size. Reduce the number
    of request tags included in the `GetWebIdentityToken` API call to reduce the token
    payload size.
    """

    _ERROR_CODE = "JWTPayloadSizeExceededException"


class MalformedCertificateSigningRequestException(STSError):
    """The certificate signing request (CSR) isn't valid. The CSR is blank, isn't a valid
    PEM-encoded PKCS #10 request, has a signature that doesn't verify, or uses a key
    type or key size that the signer doesn't support. Correct the CSR and then retry the
    request.
    """

    _ERROR_CODE = "MalformedCertificateSigningRequestException"


class MalformedPolicyDocumentException(STSError):
    """The request was rejected because the policy document was malformed. The error
    message describes the specific error.
    """

    _ERROR_CODE = "MalformedPolicyDocument"


class OutboundWebIdentityFederationDisabledException(STSError):
    """The outbound web identity federation feature is not enabled for this account. To use
    this feature, you must first enable it through the Amazon Web Services Management
    Console or API.
    """

    _ERROR_CODE = "OutboundWebIdentityFederationDisabledException"


class PackedPolicyTooLargeException(STSError):
    """The request was rejected because the session token exceeded the maximum allowed
    size. The error message reports the session token size and the maximum allowed size,
    both in bytes. Session policies and session tags add to the session token size. For
    more information, see Passing Session Tags in STS in the IAM User Guide.

    You might receive this error even though you meet the individual session policy and
    session tag limits. Monitor `SessionTokenUtilization` to track how close the session
    token is to the maximum allowed size. For more information, see IAM and STS Entity
    Character Limits in the IAM User Guide.
    """

    _ERROR_CODE = "PackedPolicyTooLarge"


class RegionDisabledException(STSError):
    """STS is not activated in the requested region for the account that is being asked to
    generate credentials. The account administrator must use the IAM console to activate
    STS in that region. For more information, see Activating and Deactivating STS in an
    Amazon Web Services Region in the IAM User Guide.
    """

    _ERROR_CODE = "RegionDisabledException"


class RegionalSignerUnavailableException(STSError):
    """The workload identity provider has a signer of the requested type, but no signer in
    the Amazon Web Services Region that you sent the request to can sign it right now.
    This can happen for the following reasons:

    - The signer isn't active yet. A newly added signer doesn't start signing until its
      scheduled start time. Retry the request after that time.
    - The certificate authority (CA) that the signer uses for `GetCertificate` can't
      issue certificates in this Region, for example because you disabled the CA, it
      expired, or it doesn't exist in this Region. Make sure that the signing CA is
      active and properly configured, or ask your administrator to check its status.
    - The account that owns the workload identity provider for `GetCertificate` isn't
      active. For example, the account is suspended or closed.
    """

    _ERROR_CODE = "RegionalSignerUnavailableException"


class ResourceNotFoundException(STSError):
    """The specified resource doesn't exist, or you don't have access to it. Verify that
    the resource identifier is correct and that you have permission to access the
    resource.
    """

    _ERROR_CODE = "ResourceNotFoundException"

    @property
    def resource_id(self) -> str | None:
        """The identifier of the resource that wasn't found, as you specified it in the
        request.
        """
        return self.response.get("ResourceId")

    @property
    def resource_type(self) -> str | None:
        """The type of the resource that wasn't found."""
        return self.response.get("ResourceType")


class SessionDurationEscalationException(STSError):
    """The requested token duration would extend the session beyond its original expiration
    time. You cannot use this operation to extend the lifetime of a session beyond what
    was granted when the session was originally created.
    """

    _ERROR_CODE = "SessionDurationEscalationException"


class SignerNotConfiguredException(STSError):
    """The workload identity provider for the calling session doesn't have a signer for the
    type of credential that you requested. To call `GetCertificate`, the provider must
    have an X.509 signer. To call `GetWebIdentityToken` with a `TokenType` of
    `JWT_SVID`, the provider must have a JWT signer. Add a signer of that type to the
    provider, or ask your administrator to add one, and then retry the request.
    """

    _ERROR_CODE = "SignerNotConfiguredException"


EXCEPTIONS: dict[str, type[STSError]] = {
    "ExpiredTokenException": ExpiredTokenException,
    "ExpiredTradeInTokenException": ExpiredTradeInTokenException,
    "IDPCommunicationError": IDPCommunicationErrorException,
    "IDPRejectedClaim": IDPRejectedClaimException,
    "InsufficientSessionLifetime": InsufficientSessionLifetimeException,
    "InvalidAttestationDocument": InvalidAttestationDocumentException,
    "InvalidAuthorizationMessageException": InvalidAuthorizationMessageException,
    "InvalidContextAssertion": InvalidContextAssertionException,
    "InvalidIdentityToken": InvalidIdentityTokenException,
    "InvalidSubjectCredentials": InvalidSubjectCredentialsException,
    "InvalidWorkloadIdentityConfiguration": InvalidWorkloadIdentityConfigurationException,
    "JWTPayloadSizeExceededException": JWTPayloadSizeExceededException,
    "MalformedCertificateSigningRequestException": MalformedCertificateSigningRequestException,
    "MalformedPolicyDocument": MalformedPolicyDocumentException,
    "OutboundWebIdentityFederationDisabledException": OutboundWebIdentityFederationDisabledException,
    "PackedPolicyTooLarge": PackedPolicyTooLargeException,
    "RegionDisabledException": RegionDisabledException,
    "RegionalSignerUnavailableException": RegionalSignerUnavailableException,
    "ResourceNotFoundException": ResourceNotFoundException,
    "SessionDurationEscalationException": SessionDurationEscalationException,
    "SignerNotConfiguredException": SignerNotConfiguredException,
}
