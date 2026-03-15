from django.urls import path
from . import views

urlpatterns = [
    path("suggestions/", views.search_suggestions, name="suggestions"),
]