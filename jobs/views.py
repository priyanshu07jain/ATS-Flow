from django.urls import reverse_lazy

from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Q

from django.views.generic import (
    CreateView,
    ListView,
    DetailView,
    UpdateView,
    DeleteView,
)

from .models import Job
from .forms import JobForm


class JobCreateView(
    LoginRequiredMixin,
    CreateView
):

    model = Job

    form_class = JobForm

    template_name = "jobs/job_form.html"

    success_url = reverse_lazy(
        "job-list"
    )

    def get_form_kwargs(self):

        kwargs = super().get_form_kwargs()

        kwargs["user"] = self.request.user

        return kwargs


class JobListView(
    LoginRequiredMixin,
    ListView
):

    model = Job

    template_name = "jobs/job_list.html"

    context_object_name = "jobs"

    def get_queryset(self):

        user = self.request.user

        if user.role == user.Role.RECRUITER:

            queryset = Job.objects.filter(
                company__owner=user
            )

        else:

            queryset = Job.objects.filter(
                is_active=True
            ).select_related(
                "company"
            )

        search = self.request.GET.get(
            "search"
        )

        location = self.request.GET.get(
            "location"
        )

        work_mode = self.request.GET.get(
            "work_mode"
        )

        employment_type = self.request.GET.get(
            "employment_type"
        )

        if search:

            queryset = queryset.filter(
                Q(title__icontains=search) |
                Q(company__name__icontains=search)
            )

        if location:

            queryset = queryset.filter(
                location__icontains=location
            )

        if work_mode:

            queryset = queryset.filter(
                work_mode=work_mode
            )

        if employment_type:

            queryset = queryset.filter(
                employment_type=employment_type
            )

        return queryset

class JobDetailView(
    LoginRequiredMixin,
    DetailView
):

    model = Job

    template_name = "jobs/job_detail.html"

    context_object_name = "job"

    slug_field = "slug"

    slug_url_kwarg = "slug"

    def get_queryset(self):

     user = self.request.user

     if user.role == user.Role.RECRUITER:

        return Job.objects.filter(
            company__owner=user
        )

     return Job.objects.filter(
        is_active=True
    )


class JobUpdateView(
    LoginRequiredMixin,
    UpdateView
):

    model = Job

    form_class = JobForm

    template_name = "jobs/job_form.html"

    success_url = reverse_lazy(
        "job-list"
    )

    slug_field = "slug"

    slug_url_kwarg = "slug"

    def get_queryset(self):

        return Job.objects.filter(
            company__owner=self.request.user
        )

    def get_form_kwargs(self):

        kwargs = super().get_form_kwargs()

        kwargs["user"] = self.request.user

        return kwargs


class JobDeleteView(
    LoginRequiredMixin,
    DeleteView
):

    model = Job

    template_name = "jobs/job_confirm_delete.html"

    success_url = reverse_lazy(
        "job-list"
    )

    slug_field = "slug"

    slug_url_kwarg = "slug"

    def get_queryset(self):

        return Job.objects.filter(
            company__owner=self.request.user
        )