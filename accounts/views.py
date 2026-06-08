from django.urls import reverse_lazy
from django.views.generic import (
    CreateView,
    DetailView,
    TemplateView,
)
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import (
    LoginView,
    LogoutView,
)

from .forms import (
    RegisterForm,
    CustomAuthenticationForm,
)
from .models import User

from companies.models import Company
from jobs.models import Job
from applications.models import (
    Application,
    ApplicationStatus,
)
from interviews.models import Interview

class RegisterView(CreateView):

    model = User

    form_class = RegisterForm

    template_name = "accounts/register.html"

    success_url = reverse_lazy(
        "login"
    )


class CustomLoginView(LoginView):

    template_name = (
        "accounts/login.html"
    )

    authentication_form = (
        CustomAuthenticationForm
    )


class HomeView(
    LoginRequiredMixin,
    TemplateView
):

    template_name = (
        "accounts/home.html"
    )

    def get_context_data(
        self,
        **kwargs
    ):

        context = super().get_context_data(
            **kwargs
        )

        user = self.request.user

        context["role"] = user.role

        if user.role == user.Role.RECRUITER:

            context["company_count"] = (
                Company.objects.filter(
                    owner=user
                ).count()
            )

            context["job_count"] = (
                Job.objects.filter(
                    company__owner=user
                ).count()
            )

            context["active_job_count"] = (
                Job.objects.filter(
                    company__owner=user,
                    is_active=True
                ).count()
            )

            context["application_count"] = (
                Application.objects.filter(
                    job__company__owner=user
                ).count()
            )

            context["interview_count"] = (
                Application.objects.filter(
                    job__company__owner=user,
                    status=ApplicationStatus.INTERVIEWING
                ).count()
            )

            context["offer_count"] = (
                Application.objects.filter(
                    job__company__owner=user,
                    status=ApplicationStatus.OFFER
                ).count()
            )

            context["hire_count"] = (
                Application.objects.filter(
                    job__company__owner=user,
                    status=ApplicationStatus.HIRED
                ).count()
            )

            context["recent_applications"] = (
                Application.objects.filter(
                    job__company__owner=user
                )
                .select_related(
                    "candidate",
                    "job"
                )
                .order_by(
                    "-applied_at"
                )[:5]
            )

        elif user.role == user.Role.CANDIDATE:

            context["available_jobs"] = (
                Job.objects.filter(
                    is_active=True
                ).count()
            )

            context["application_count"] = (
                Application.objects.filter(
                    candidate=user
                ).count()
            )
            context["upcoming_interviews"] = (
    Interview.objects.filter(
        application__candidate=user
    )
    .select_related(
        "application",
        "application__job"
    )
    .order_by(
        "scheduled_at"
    )[:5]
)

        return context


class CustomLogoutView(
    LogoutView
):
    pass


class ProfileView(
    LoginRequiredMixin,
    DetailView
):

    model = User

    template_name = (
        "accounts/profile.html"
    )

    context_object_name = (
        "user_obj"
    )

    def get_object(
        self
    ):
        return self.request.user