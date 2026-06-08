from django import forms

from .models import Application



class ApplicationForm(forms.ModelForm):

    class Meta:

        model = Application

        fields = (
            "resume",
            "cover_letter",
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
            
            
            
class ApplicationStatusForm(forms.ModelForm):

 class Meta:

    model = Application

    fields = (
        "status",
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

    self.fields[
        "status"
    ].widget.attrs.update(
        {
            "class": "form-select"
        }
    )

