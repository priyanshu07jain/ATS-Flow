from django.db import models

from accounts.models import User
from jobs.models import Job


class ApplicationStatus(models.TextChoices):

    APPLIED = "APPLIED", "Applied"

    SCREENING = "SCREENING", "Screening"

    INTERVIEWING = "INTERVIEWING", "Interviewing"
    
    OFFER = "OFFER", "Offer"

    HIRED = "HIRED", "Hired"

    REJECTED = "REJECTED", "Rejected"

class Application(models.Model):

    candidate = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="applications"
    )

    job = models.ForeignKey(
        Job,
        on_delete=models.CASCADE,
        related_name="applications"
    )

    resume = models.FileField(
        upload_to="resumes/"
    )

    cover_letter = models.TextField(
        blank=True
    )

    status = models.CharField(
        max_length=20,
        choices=ApplicationStatus.choices,
        default=ApplicationStatus.APPLIED
    )

    applied_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:

        ordering = ["-applied_at"]

        constraints = [

        models.UniqueConstraint(
            fields=[
                "candidate",
                "job"
            ],
            name="unique_candidate_job_application"
        )

        ]   
    def __str__(self):

        return (
            f"{self.candidate.username} - "
            f"{self.job.title}"
        )



