from django import forms

from .models import Interview


class InterviewForm(
    forms.ModelForm
):

    class Meta:

        model = Interview

        fields = (
            "round_number",
            "round_name",
            "scheduled_at",
            "meeting_link",
            "feedback",
        )

        widgets = {

            "scheduled_at":
            forms.DateTimeInput(
                attrs={
                    "type":
                    "datetime-local"
                }
            )

        }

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
                    "class":
                    "form-control"
                }
            )