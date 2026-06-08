from django import forms

from .models import Job
from companies.models import Company


class JobForm(forms.ModelForm):

    class Meta:

        model = Job

        fields = (
            "company",
            "title",
            "description",
            "requirements",
            "location",
            "work_mode",
            "salary_min",
            "salary_max",
            "experience_min",
            "experience_max",
            "employment_type",
            "application_deadline",
            "is_active",
        )

        widgets = {

            "application_deadline": forms.DateInput(
                attrs={
                    "type": "date",
                    "class": "form-control",
                }
            ),

            "description": forms.Textarea(
                attrs={
                    "rows": 4,
                    "class": "form-control",
                }
            ),

            "requirements": forms.Textarea(
                attrs={
                    "rows": 4,
                    "class": "form-control",
                }
            ),
        }

    def __init__(
        self,
        *args,
        user=None,
        **kwargs
    ):

        super().__init__(*args, **kwargs)

        if user:

            self.fields[
                "company"
            ].queryset = Company.objects.filter(
                owner=user
            )

        self.fields[
            "company"
        ].empty_label = "Select Company"

        for name, field in self.fields.items():

            if name != "application_deadline":

                existing_class = (
                    field.widget.attrs.get(
                        "class",
                        ""
                    )
                )

                field.widget.attrs.update(
                    {
                        "class": (
                            f"{existing_class} form-control"
                        ).strip()
                    }
                )