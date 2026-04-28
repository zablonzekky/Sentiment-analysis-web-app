"""Custom API exceptions."""

from rest_framework.exceptions import APIException


class UpstreamConnectorException(APIException):
    """Raised when external ingestion providers fail."""

    status_code = 503
    default_code = "upstream_connector_error"
    default_detail = "Upstream connector is unavailable."
