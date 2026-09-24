from rest_framework.pagination import PageNumberPagination
from rest_framework.response import Response
from django.core.paginator import InvalidPage
from rest_framework.exceptions import NotFound


class LoungeGetPagination(PageNumberPagination):

    page_size_query_param = "per_page"
    max_page_size = 100
    page_size = 10
    allowed_page_sizes = [10, 20, 50, 100]

    def paginate_queryset(self, queryset, request, view=None):
        """
        Paginate a queryset if required, either returning a
        page object, or `None` if pagination is not configured for this view.
        """
        page_size = None
        self.request = request
        current_page_from_request = self.get_page_size(request)
        for actual_size in reversed(self.allowed_page_sizes):
            if actual_size <= current_page_from_request:
                page_size = actual_size
                break

        if not page_size:
            return None

        paginator = self.django_paginator_class(queryset, page_size)
        page_number = self.get_page_number(request, paginator) or 1

        try:
            self.page = paginator.page(page_number)
        except InvalidPage as exc:
            msg = self.invalid_page_message.format(
                page_number=page_number, message=str(exc)
            )
            raise NotFound(msg)

        # print("items on current page: ", len(self.page.object_list))
        # print("data: ", self.page.object_list)
        # print("total pages: ", self.page.paginator.num_pages)
        # print("current page: ", self.page.number)
        # if paginator.num_pages > 1 and self.template is not None:
        #     # The browsable API should display pagination controls.
        #     self.display_page_controls = True

        return list(self.page.object_list)

    def get_paginated_response(self, data):
        return Response(
            {
                "total_items": self.page.paginator.count,
                "items_per_page": len(self.page.object_list),
                "total_pages": self.page.paginator.num_pages,
                "current_page": self.page.number,
                "next": self.get_next_link(),
                "previous": self.get_previous_link(),
                "results": data,
            }
        )
