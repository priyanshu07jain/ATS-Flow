from django.db import models

from applications.models import Application


class InterviewResult(models.TextChoices):

    PENDING = "PENDING", "Pending"

    PASSED = "PASSED", "Passed"

    FAILED = "FAILED", "Failed"

    NO_SHOW = "NO_SHOW", "No Show"


class Interview(models.Model):

    application = models.ForeignKey(
        Application,
        on_delete=models.CASCADE,
        related_name="interviews"
    )

    round_number = models.PositiveIntegerField()

    round_name = models.CharField(
        max_length=255
    )

    scheduled_at = models.DateTimeField()

    meeting_link = models.URLField()

    feedback = models.TextField(
        blank=True
    )

    result = models.CharField(
        max_length=20,
        choices=InterviewResult.choices,
        default=InterviewResult.PENDING
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:

        ordering = [
            "round_number"
        ]

    def __str__(self):

        return (
            f"{self.application} - "
            f"Round {self.round_number}"
        )