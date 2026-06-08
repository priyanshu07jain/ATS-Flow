from django.contrib.auth.mixins import (
    LoginRequiredMixin
)

from django.urls import reverse_lazy

from django.views.generic import (
    UpdateView
)

from .models import CandidateProfile
from django.views.generic import DetailView

from .forms import CandidateProfileForm


class CandidateProfileUpdateView(
    LoginRequiredMixin,
    UpdateView
):

    model = CandidateProfile

    form_class = (
        CandidateProfileForm
    )

    template_name = (
        "candidates/profile_form.html"
    )

    success_url = reverse_lazy(
    "candidate-profile"
)

    def get_object(
        self
    ):

        return (
            self.request.user
            .candidate_profile
        )
        
        
        
class CandidateProfileDetailView(
    LoginRequiredMixin,
    DetailView
):

    model = CandidateProfile

    template_name = (
        "candidates/profile_detail.html"
    )

    context_object_name = (
        "profile"
    )

    def get_object(self):

        profile, created = (
            CandidateProfile.objects.get_or_create(
                user=self.request.user
            )
        )

        return profile