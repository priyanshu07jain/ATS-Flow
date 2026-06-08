from django.urls import path

from .views import (
    InterviewCreateView
)

urlpatterns = [

    path(
        "schedule/<int:pk>/",
        InterviewCreateView.as_view(),
        name="interview-create"
    )

]