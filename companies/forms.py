from django import forms

from .models import Company


class CompanyForm(forms.ModelForm):

    class Meta:
        model = Company

        fields = (
            "name",
            "description",
            "website",
            "email",
            "phone",
            "logo",
        )

    def __init__(self, *args, **kwargs):

        super().__init__(*args, **kwargs)

        for field in self.fields.values():

            field.widget.attrs.update(
                {
                    "class": "form-control"
                }
            )