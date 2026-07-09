from django.contrib.admin.views.autocomplete import AutocompleteJsonView as Base
from django.http import JsonResponse


class AutocompleteJsonView(Base):
    """Overriding django admin's AutocompleteJsonView"""

    model_admin = None
    paginate_by = 20

    def __init__(self, **kwargs):
        self.model_admin = kwargs.pop("model_admin", self.model_admin)
        super().__init__(**kwargs)

    @staticmethod
    def display_text(obj):
        """
        Hook to specify means for converting object to string for endpoint.
        """
        return str(obj)

    def get_queryset(self):
        queryset = self.model_admin.get_queryset(self.request)
        if self.term:
            queryset, _ = self.model_admin.get_search_results(
                self.request, queryset, self.term
            )
        return queryset

    def get(self, request, *args, **kwargs):
        self.request = request
        self.term = request.GET.get("term", "")
        self.object_list = self.get_queryset()
        paginator = self.model_admin.get_paginator(request, self.object_list, self.paginate_by)
        page_obj = paginator.get_page(request.GET.get("page", 1))
        return JsonResponse(
            {
                "results": [
                    {"id": str(obj.pk), "text": self.display_text(obj)}
                    for obj in page_obj.object_list
                ],
                "pagination": {"more": page_obj.has_next()},
            }
        )
