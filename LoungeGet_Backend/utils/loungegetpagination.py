from rest_framework.pagination import PageNumberPagination
from rest_framework.response import Response


class LoungeGetPagination(PageNumberPagination):

    page_size = 10
    page_size_query_param = "per_page"
    max_page_size = 100

    allowed_page_sizes = [10, 25, 50, 100]

    def get_page_size(self, request):

        requested_size = super().get_page_size(request)

        if requested_size is None:
            return self.page_size

        for actual_size in reversed(self.allowed_page_sizes):
            if actual_size <= requested_size:
                return actual_size

        return self.allowed_page_sizes[0]

    def get_paginated_response(self, data):

        return Response(
            {
                "total_items": self.page.paginator.count,
                "items_per_page": self.page.paginator.per_page,
                "total_pages": self.page.paginator.num_pages,
                "current_page": self.page.number,
                "next": self.get_next_link(),
                "previous": self.get_previous_link(),
                "results": data,
            }
        )
