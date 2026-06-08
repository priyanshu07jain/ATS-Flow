from django import forms

from .models import CandidateProfile


class CandidateProfileForm(
    forms.ModelForm
):

    class Meta:

        model = CandidateProfile

        fields = (
            "headline",
            "skills",
            "experience_years",
            "education",
            "linkedin_url",
            "github_url",
            "portfolio_url",
            "current_resume",
        )

    def __init__(
        self,
        *args,
        **kwargs
    ):

        super().__init__(
            *args,
            **kwargs
        )

        for field in self.fields.values():

            field.widget.attrs.update(
                {
                    "class": "form-control"
                }
            )