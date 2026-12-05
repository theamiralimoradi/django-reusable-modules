import pytest
from django_toolkit_common.pagination import paginate

def test_per_page_must_be_positive():
    with pytest.raises(ValueError,match="per_page"):
        paginate([],1,per_page=0)

def test_pagination_returns_page_object():
    page=paginate([1,2,3],1,per_page=2)
    assert list(page.object_list)==[1,2]
    assert page.number==1
