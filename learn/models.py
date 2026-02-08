from __future__ import annotations

from django.db import models
from django.utils import timezone

from core.models import QuitProfile


class LearnModule(models.Model):
    slug = models.SlugField(unique=True)
    title = models.CharField(max_length=120)
    minutes = models.PositiveSmallIntegerField(default=3)
    body_html = models.TextField()
    points = models.PositiveIntegerField(default=10)
    is_active = models.BooleanField(default=True)

    def __str__(self) -> str:
        return self.title


class QuizQuestion(models.Model):
    module = models.ForeignKey(LearnModule, on_delete=models.CASCADE)
    question = models.CharField(max_length=240)
    options = models.JSONField(default=list)
    correct_index = models.PositiveSmallIntegerField(default=0)
    explanation = models.TextField(blank=True)

    def __str__(self) -> str:
        return self.question


class ModuleCompletion(models.Model):
    profile = models.ForeignKey(QuitProfile, on_delete=models.CASCADE)
    module = models.ForeignKey(LearnModule, on_delete=models.CASCADE)
    completed_at = models.DateTimeField(default=timezone.now)

    class Meta:
        unique_together = ("profile", "module")
