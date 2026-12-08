from django.db import models

from assessment_management.models import Assessment
from accounts.models import User


class Submission(models.Model):

    assessment = models.ForeignKey(
        Assessment,
        on_delete=models.CASCADE
    )

    student = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    STATUS_CHOICES = (
        ("started", "Started"),
        ("completed", "Completed")
    )

    status = models.CharField(
        max_length=50,
        choices=STATUS_CHOICES,
        default="started"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    submitted_at = models.DateTimeField(
        null=True,
        blank=True
    )

    class Meta:
        unique_together = ["assessment", "student"]

    def __str__(self):
        return f"{self.student.username} - {self.assessment}"