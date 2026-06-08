from django.urls import path

from .views import (
    JobCreateView,
    JobListView,
    JobDetailView,
    JobUpdateView,
    JobDeleteView,
)

urlpatterns = [

    path(
        "",
        JobListView.as_view(),
        name="job-list"
    ),

    path(
        "create/",
        JobCreateView.as_view(),
        name="job-create"
    ),

    path(
        "<slug:slug>/",
        JobDetailView.as_view(),
        name="job-detail"
    ),

    path(
        "<slug:slug>/edit/",
        JobUpdateView.as_view(),
        name="job-update"
    ),

    path(
        "<slug:slug>/delete/",
        JobDeleteView.as_view(),
        name="job-delete"
    ),
]