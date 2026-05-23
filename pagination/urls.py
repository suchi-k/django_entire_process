from django.urls import path, include

from .views import (school_list_view,
                    school_detail_view)

# URLs for DRF Function Based Views
urlpatterns = [
path('api/school/', school_list_view, name='school_list_view'),
path('api/detail/<int:id>/', school_detail_view, name='school_detail_view'),
]