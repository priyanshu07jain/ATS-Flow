from django import forms

from .models import User


from django.contrib.auth.forms import (
    UserCreationForm,
    AuthenticationForm,
)
class RegisterForm(UserCreationForm):
    def __init__(self, *args, **kwargs):

        super().__init__(*args, **kwargs)
        self.fields["role"].choices = [
        ("", "Select Role"),
    ] + list(User.Role.choices)

        for field_name in [
            "username",
            "email",
            "phone_number",
            "password1",
            "password2",
        ]:

            self.fields[field_name].widget.attrs.update(
                {
                    "class": "form-control",
                }
            )

        self.fields["role"].widget.attrs.update(
            {
                "class": "form-select",
            }
        )


    class Meta:
        model = User

        fields = (
            "username",
            "email",
            "role",
            "phone_number",
            "password1",
            "password2",
        )

    def clean_role(self):
        role = self.cleaned_data.get("role")

        if not role:
            raise forms.ValidationError(
                "Please select a role."
            )

        return role
    
    
class CustomAuthenticationForm(AuthenticationForm):

    def __init__(self, *args, **kwargs):

        super().__init__(*args, **kwargs)

        self.fields["username"].widget.attrs.update(
            {
                "class": "form-control",
                "placeholder": "Enter your username",
            }
        )

        self.fields["password"].widget.attrs.update(
            {
                "class": "form-control",
                "placeholder": "Enter your password",
            }
        )