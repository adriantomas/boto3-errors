# Auto-generated. Do not edit manually.
from typing import Any

from boto3_errors._base import Boto3Error


class ECRPUBLICError(Boto3Error):
    _SERVICE = "ecr-public"


class AssociationAlreadyExistsException(ECRPUBLICError):
    """One of the specified repositories is already associated with another repository. A
    repository can have only one associated repository. Use `DisassociateRepositories`
    to remove the existing association, then try again.
    """

    _ERROR_CODE = "AssociationAlreadyExistsException"


class AssociationNotFoundException(ECRPUBLICError):
    """The specified repositories aren't associated. Check the repository names and types,
    and use `DescribePremiumRepositories` or `DescribeRepositories` to check the current
    association.
    """

    _ERROR_CODE = "AssociationNotFoundException"


class ConflictException(ECRPUBLICError):
    """Another operation is in progress on the same resource. Wait and then retry the
    request.
    """

    _ERROR_CODE = "ConflictException"


class DeletionNotAllowedException(ECRPUBLICError):
    """You can't delete this image directly because the premium repository is no longer in
    the `DRAFT` state. To remove the image, use `SetImageStatus` to deprecate it.
    """

    _ERROR_CODE = "DeletionNotAllowedException"


class EmptyUploadException(ECRPUBLICError):
    """The specified layer upload doesn't contain any layer parts."""
    _ERROR_CODE = "EmptyUploadException"


class EntitlementNotFoundException(ECRPUBLICError):
    """You don't have an active Amazon Web Services Marketplace entitlement for the
    specified premium repository, the repository doesn't exist, or the repository isn't
    available yet. Check the registry alias and repository name, and use
    `DescribeEntitledRepositories` to list the premium repositories that you're entitled
    to.
    """

    _ERROR_CODE = "EntitlementNotFoundException"


class ImageAlreadyExistsException(ECRPUBLICError):
    """The specified image has already been pushed, and there were no changes to the
    manifest or image tag after the last push.
    """

    _ERROR_CODE = "ImageAlreadyExistsException"


class ImageDigestDoesNotMatchException(ECRPUBLICError):
    """The specified image digest doesn't match the digest that Amazon ECR calculated for
    the image.
    """

    _ERROR_CODE = "ImageDigestDoesNotMatchException"


class ImageNotFoundException(ECRPUBLICError):
    """The image requested doesn't exist in the specified repository. Check the image tag
    or digest. To list the images in a repository, use `DescribeImages` or
    `DescribeImageTags`, or for a premium repository that you're entitled to,
    `DescribeEntitledImages` or `DescribeEntitledImageTags`.
    """

    _ERROR_CODE = "ImageNotFoundException"


class ImageTagAlreadyExistsException(ECRPUBLICError):
    """The specified image is tagged with a tag that already exists. The repository is
    configured for tag immutability.
    """

    _ERROR_CODE = "ImageTagAlreadyExistsException"


class InvalidLayerException(ECRPUBLICError):
    """The layer digest calculation performed by Amazon ECR when the image layer doesn't
    match the digest specified.
    """

    _ERROR_CODE = "InvalidLayerException"


class InvalidLayerPartException(ECRPUBLICError):
    """The layer part size isn't valid, or the first byte specified isn't consecutive to
    the last byte of a previous layer part upload.
    """

    _ERROR_CODE = "InvalidLayerPartException"

    @property
    def last_valid_byte_received(self) -> int | None:
        """The position of the last byte of the layer part."""
        return self.response.get("lastValidByteReceived")

    @property
    def registry_id(self) -> str | None:
        """The Amazon Web Services account ID that's associated with the layer part."""
        return self.response.get("registryId")

    @property
    def repository_name(self) -> str | None:
        """The name of the repository."""
        return self.response.get("repositoryName")

    @property
    def upload_id(self) -> str | None:
        """The upload ID that's associated with the layer part."""
        return self.response.get("uploadId")


class InvalidParameterException(ECRPUBLICError):
    """The specified parameter is invalid. Review the available parameters for the API
    request.
    """

    _ERROR_CODE = "InvalidParameterException"


class InvalidTagParameterException(ECRPUBLICError):
    """An invalid parameter has been specified. Tag keys can have a maximum character
    length of 128 characters, and tag values can have a maximum length of 256
    characters.
    """

    _ERROR_CODE = "InvalidTagParameterException"


class LayerAlreadyExistsException(ECRPUBLICError):
    """The image layer already exists in the associated repository."""
    _ERROR_CODE = "LayerAlreadyExistsException"


class LayerPartTooSmallException(ECRPUBLICError):
    """Layer parts must be at least 5 MiB in size."""
    _ERROR_CODE = "LayerPartTooSmallException"


class LayersNotFoundException(ECRPUBLICError):
    """The specified layers can't be found, or the specified layer isn't valid for this
    repository.
    """

    _ERROR_CODE = "LayersNotFoundException"


class LimitExceededException(ECRPUBLICError):
    """The operation didn't succeed because it would have exceeded a service limit for your
    account. For more information, see Amazon ECR Public service quotas in the Amazon
    Elastic Container Registry Public User Guide.
    """

    _ERROR_CODE = "LimitExceededException"


class PublisherReportNotFoundException(ECRPUBLICError):
    """The specified publisher report can't be found. Check the report ID, and use
    `ListPublisherReports` to list the available reports.
    """

    _ERROR_CODE = "PublisherReportNotFoundException"


class ReferencedImagesNotFoundException(ECRPUBLICError):
    """The manifest list is referencing an image that doesn't exist."""
    _ERROR_CODE = "ReferencedImagesNotFoundException"


class RegistryNotFoundException(ECRPUBLICError):
    """The registry doesn't exist."""
    _ERROR_CODE = "RegistryNotFoundException"


class RepositoryAlreadyExistsException(ECRPUBLICError):
    """The specified repository already exists in the specified registry. Choose a
    different repository name, or use the existing repository.
    """

    _ERROR_CODE = "RepositoryAlreadyExistsException"


class RepositoryCatalogDataNotFoundException(ECRPUBLICError):
    """The repository catalog data doesn't exist. Use `PutRepositoryCatalogData` or
    `PutPremiumRepositoryCatalogData` to set the catalog data for the repository.
    """

    _ERROR_CODE = "RepositoryCatalogDataNotFoundException"


class RepositoryNotEmptyException(ECRPUBLICError):
    """The specified repository contains images. Remove the images from the repository,
    then try again. For a free repository, you can also delete the repository and its
    images with the `force` parameter of `DeleteRepository`. `DeletePremiumRepository`
    doesn't support `force`.
    """

    _ERROR_CODE = "RepositoryNotEmptyException"


class RepositoryNotFoundException(ECRPUBLICError):
    """The specified repository can't be found. Check the spelling of the specified
    repository and ensure that you're performing operations on the correct registry.
    """

    _ERROR_CODE = "RepositoryNotFoundException"


class RepositoryPolicyNotFoundException(ECRPUBLICError):
    """The specified repository and registry combination doesn't have an associated
    repository policy. Use `SetRepositoryPolicy` or `SetPremiumRepositoryPolicy` to set
    a policy on the repository.
    """

    _ERROR_CODE = "RepositoryPolicyNotFoundException"


class ScanNotFoundException(ECRPUBLICError):
    """The specified image scan can't be found. Make sure that the image has been scanned."""
    _ERROR_CODE = "ScanNotFoundException"


class ServerException(ECRPUBLICError):
    """These errors are usually caused by a server-side issue. Retry the request. If it
    continues to fail, contact Amazon Web Services Support.
    """

    _ERROR_CODE = "ServerException"


class TooManyTagsException(ECRPUBLICError):
    """The list of tags on the repository is over the limit. A repository can have up to 50
    tags. Remove tags with `UntagResource`, or specify fewer tags, then try again.
    """

    _ERROR_CODE = "TooManyTagsException"


class UnsupportedCommandException(ECRPUBLICError):
    """The action isn't supported in this Region. Check that the action is available in the
    Amazon Web Services Region that you're using, and try again in a supported Region.
    """

    _ERROR_CODE = "UnsupportedCommandException"


class UploadNotFoundException(ECRPUBLICError):
    """The upload can't be found, or the specified upload ID isn't valid for this
    repository.
    """

    _ERROR_CODE = "UploadNotFoundException"


class ValidationException(ECRPUBLICError):
    """There was an error validating the request. Check the request parameters and try
    again.
    """

    _ERROR_CODE = "ValidationException"


EXCEPTIONS: dict[str, type[ECRPUBLICError]] = {
    "AssociationAlreadyExistsException": AssociationAlreadyExistsException,
    "AssociationNotFoundException": AssociationNotFoundException,
    "ConflictException": ConflictException,
    "DeletionNotAllowedException": DeletionNotAllowedException,
    "EmptyUploadException": EmptyUploadException,
    "EntitlementNotFoundException": EntitlementNotFoundException,
    "ImageAlreadyExistsException": ImageAlreadyExistsException,
    "ImageDigestDoesNotMatchException": ImageDigestDoesNotMatchException,
    "ImageNotFoundException": ImageNotFoundException,
    "ImageTagAlreadyExistsException": ImageTagAlreadyExistsException,
    "InvalidLayerException": InvalidLayerException,
    "InvalidLayerPartException": InvalidLayerPartException,
    "InvalidParameterException": InvalidParameterException,
    "InvalidTagParameterException": InvalidTagParameterException,
    "LayerAlreadyExistsException": LayerAlreadyExistsException,
    "LayerPartTooSmallException": LayerPartTooSmallException,
    "LayersNotFoundException": LayersNotFoundException,
    "LimitExceededException": LimitExceededException,
    "PublisherReportNotFoundException": PublisherReportNotFoundException,
    "ReferencedImagesNotFoundException": ReferencedImagesNotFoundException,
    "RegistryNotFoundException": RegistryNotFoundException,
    "RepositoryAlreadyExistsException": RepositoryAlreadyExistsException,
    "RepositoryCatalogDataNotFoundException": RepositoryCatalogDataNotFoundException,
    "RepositoryNotEmptyException": RepositoryNotEmptyException,
    "RepositoryNotFoundException": RepositoryNotFoundException,
    "RepositoryPolicyNotFoundException": RepositoryPolicyNotFoundException,
    "ScanNotFoundException": ScanNotFoundException,
    "ServerException": ServerException,
    "TooManyTagsException": TooManyTagsException,
    "UnsupportedCommandException": UnsupportedCommandException,
    "UploadNotFoundException": UploadNotFoundException,
    "ValidationException": ValidationException,
}
