from django.core.paginator import Paginator
from django.db.models import QuerySet

def paginate(queryset: QuerySet, page: int | str | None, per_page: int = 20):
    if per_page < 1:
        raise ValueError("per_page must be greater than zero")
    return Paginator(queryset,per_page).get_page(page)
