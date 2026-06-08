from django.contrib import messages
from django.http import HttpResponseForbidden
from django.shortcuts import get_object_or_404, redirect

from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import CreateView, ListView
from django.urls import reverse_lazy

from jobs.models import Job

from .models import Application
from .forms import ApplicationForm
from django.views.generic import UpdateView
from .forms import (
    ApplicationForm,
    ApplicationStatusForm
)
from django.views.generic import DetailView

class ApplicationCreateView(
    LoginRequiredMixin,
    CreateView
):

    model = Application

    form_class = ApplicationForm

    template_name = (
        "applications/application_form.html"
    )

    success_url = reverse_lazy(
        "my-applications"
    )

    def dispatch(
        self,
        request,
        *args,
        **kwargs
    ):

        if (
            request.user.role !=
            request.user.Role.CANDIDATE
        ):
            return HttpResponseForbidden(
                "Only candidates can apply."
            )

        self.job = get_object_or_404(
            Job,
            slug=kwargs["slug"]
        )

        if Application.objects.filter(
            candidate=request.user,
            job=self.job
        ).exists():

            messages.warning(
                request,
                "You have already applied for this job."
            )

            return redirect(
                "job-detail",
                slug=self.job.slug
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

        form.instance.candidate = (
            self.request.user
        )

        form.instance.job = (
            self.job
        )

        messages.success(
            self.request,
            "Application submitted successfully."
        )

        return super().form_valid(
            form
        )


class MyApplicationsView(
    LoginRequiredMixin,
    ListView
):

    model = Application

    template_name = (
        "applications/my_applications.html"
    )

    context_object_name = (
        "applications"
    )

    def get_queryset(
        self
    ):

        return Application.objects.filter(
            candidate=self.request.user
        ).select_related(
            "job",
            "job__company"
        )
        
        
        
class RecruiterApplicationListView(
    LoginRequiredMixin,
    ListView
):

    model = Application

    template_name = (
        "applications/recruiter_applications.html"
    )

    context_object_name = (
        "applications"
    )

    def get_queryset(self):

        return Application.objects.filter(
            job__company__owner=self.request.user
        ).select_related(
            "candidate",
            "job",
            "job__company"
        )
        
class ApplicationStatusUpdateView(
    LoginRequiredMixin,
    UpdateView
):

    model = Application

    form_class = (
        ApplicationStatusForm
    )

    template_name = (
        "applications/application_status_update.html"
    )

    success_url = reverse_lazy(
        "recruiter-applications"
    )

    def get_queryset(self):

        return Application.objects.filter(
            job__company__owner=self.request.user
        )
        
        
        
class ApplicationDetailView(
    LoginRequiredMixin,
    DetailView
):

    model = Application

    template_name = (
        "applications/application_detail.html"
    )

    context_object_name = (
        "application"
    )

    def get_queryset(self):

        return Application.objects.filter(
            job__company__owner=self.request.user
        ).select_related(
            "candidate",
            "job"
        )