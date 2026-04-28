"""Pagination configuration."""

from rest_framework.pagination import PageNumberPagination


class StandardPagination(PageNumberPagination):
    """Default page number pagination."""

    page_size = 25
    page_size_query_param = "page_size"
    max_page_size = 100
