from django.urls import path

from .views import (
    CandidateProfileDetailView,
    CandidateProfileUpdateView,
)

urlpatterns = [

    path(
        "profile/",
        CandidateProfileDetailView.as_view(),
        name="candidate-profile"
    ),

    path(
        "profile/edit/",
        CandidateProfileUpdateView.as_view(),
        name="candidate-profile-edit"
    ),

]