from django.shortcuts import (
    get_object_or_404
)

from django.urls import (
    reverse_lazy
)

from django.views.generic import (
    CreateView
)

from applications.models import (
    Application,
    ApplicationStatus
)

from .models import Interview

from .forms import InterviewForm
from django.core.mail import send_mail
from django.conf import settings

class InterviewCreateView(
    CreateView
):

    model = Interview

    form_class = InterviewForm

    template_name = (
        "interviews/interview_form.html"
    )

    def dispatch(
        self,
        request,
        *args,
        **kwargs
    ):

        self.application = (
            get_object_or_404(
                Application,
                pk=kwargs["pk"]
            )
        )

        return super().dispatch(
            request,
            *args,
            **kwargs
        )

    def form_valid(
        self,
        form
    ):

        form.instance.application = (
            self.application
        )

        self.application.status = (
            ApplicationStatus.INTERVIEW
        )

        self.application.save()
        send_mail(

    subject=(
        "Interview Scheduled"
    ),

    message=(
        f"""
Hello {self.application.candidate.username},

Your interview for
{self.application.job.title}
has been scheduled.

Date:
{form.instance.scheduled_at}

Meeting Link:
{form.instance.meeting_link}

Good luck.
"""
    ),

    from_email=(
        settings.DEFAULT_FROM_EMAIL
    ),

    recipient_list=[
        self.application
        .candidate
        .email
    ],

    fail_silently=False,
)

        return super().form_valid(
            form
        )

    def get_success_url(
        self
    ):

        return reverse_lazy(
            "application-detail",
            kwargs={
                "pk":
                self.application.pk
            }
        )