from django.urls import reverse_lazy

from django.contrib.auth.mixins import LoginRequiredMixin

from django.views.generic import (
    CreateView,
    ListView,
    DetailView,
)

from .models import Company
from .forms import CompanyForm
from django.views.generic import UpdateView
from django.views.generic import DeleteView


class CompanyCreateView(
    LoginRequiredMixin,
    CreateView
):

    model = Company

    form_class = CompanyForm

    template_name = "companies/company_form.html"

    success_url = reverse_lazy(
        "company-list"
    )

    def form_valid(self, form):

        form.instance.owner = self.request.user

        return super().form_valid(form)


class CompanyListView(
    LoginRequiredMixin,
    ListView
):

    model = Company

    template_name = "companies/company_list.html"

    context_object_name = "companies"

    def get_queryset(self):

        return Company.objects.filter(
            owner=self.request.user
        )


class CompanyDetailView(
    LoginRequiredMixin,
    DetailView
):

    model = Company

    template_name = "companies/company_detail.html"

    context_object_name = "company"

    def get_queryset(self):

        return Company.objects.filter(
            owner=self.request.user
        )
class CompanyUpdateView(
    LoginRequiredMixin,
    UpdateView
):

    model = Company

    form_class = CompanyForm

    template_name = "companies/company_form.html"

    success_url = reverse_lazy(
        "company-list"
    )

    def get_queryset(self):

        return Company.objects.filter(
            owner=self.request.user
        )
        
        
class CompanyDeleteView(
    LoginRequiredMixin,
    DeleteView
):

    model = Company

    template_name = "companies/company_confirm_delete.html"

    success_url = reverse_lazy(
        "company-list"
    )

    def get_queryset(self):

        return Company.objects.filter(
            owner=self.request.user
        )