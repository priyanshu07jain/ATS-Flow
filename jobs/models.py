# jobs/models.py

from django.db import models
from django.utils.text import slugify

from companies.models import Company
from django.core.exceptions import ValidationError


class EmploymentType(models.TextChoices):

    FULL_TIME = "FULL_TIME", "Full Time"
    PART_TIME = "PART_TIME", "Part Time"
    CONTRACT = "CONTRACT", "Contract"
    INTERNSHIP = "INTERNSHIP", "Internship"


class WorkMode(models.TextChoices):

    REMOTE = "REMOTE", "Remote"
    HYBRID = "HYBRID", "Hybrid"
    ONSITE = "ONSITE", "On Site"


class Job(models.Model):

    company = models.ForeignKey(
        Company,
        on_delete=models.CASCADE,
        related_name="jobs"
    )

    title = models.CharField(
        max_length=255
    )

    slug = models.SlugField(
        unique=True,
        blank=True
    )

    description = models.TextField()

    requirements = models.TextField()

    location = models.CharField(
        max_length=255
    )

    work_mode = models.CharField(
        max_length=20,
        choices=WorkMode.choices,
        default=WorkMode.ONSITE
    )

    salary_min = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        null=True,
        blank=True
    )

    salary_max = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        null=True,
        blank=True
    )

    experience_min = models.PositiveIntegerField(
        default=0
    )

    experience_max = models.PositiveIntegerField(
        default=0
    )

    employment_type = models.CharField(
        max_length=20,
        choices=EmploymentType.choices,
        default=EmploymentType.FULL_TIME
    )

    application_deadline = models.DateField(
        null=True,
        blank=True
    )

    is_active = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:

        ordering = ["-created_at"]

        verbose_name = "Job"

        verbose_name_plural = "Jobs"
    
    
    def clean(self):
        if (
        self.salary_min is not None
        and self.salary_max is not None
        and self.salary_min > self.salary_max
        ):
         raise ValidationError(
            "Minimum salary cannot exceed maximum salary."
        )

        if (
        self.experience_min >
        self.experience_max
        ):
         raise ValidationError(
            "Minimum experience cannot exceed maximum experience."
        )
    

    def save(self, *args, **kwargs):

        if not self.slug:
            self.slug = slugify(self.title)

        super().save(*args, **kwargs)

    def __str__(self):
        return self.title