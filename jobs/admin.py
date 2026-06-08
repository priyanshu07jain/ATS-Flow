# jobs/admin.py

from django.contrib import admin

from .models import Job


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "company",
        "employment_type",
        "work_mode",
        "is_active",
        "created_at",
    )

    search_fields = (
        "title",
        "company__name",
    )

    list_filter = (
        "employment_type",
        "work_mode",
        "is_active",
    )

    prepopulated_fields = {
        "slug": ("title",)
    }