from __future__ import annotations

from django.db import models
from django.utils import timezone

from core.models import QuitProfile


class QuestType(models.TextChoices):
    DAILY = "daily", "Harian"
    WEEKLY = "weekly", "Mingguan"
    RECOVERY = "recovery", "Pemulihan"


class Quest(models.Model):
    title = models.CharField(max_length=120)
    type = models.CharField(max_length=10, choices=QuestType.choices)
    points = models.PositiveIntegerField(default=5)
    is_active = models.BooleanField(default=True)

    def __str__(self) -> str:
        return f"{self.type}: {self.title}"


class QuestCompletion(models.Model):
    profile = models.ForeignKey(QuitProfile, on_delete=models.CASCADE)
    quest = models.ForeignKey(Quest, on_delete=models.CASCADE)
    date = models.DateField(default=timezone.localdate)
    completed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        unique_together = ("profile", "quest", "date")


class Achievement(models.Model):
    code = models.CharField(max_length=40, unique=True)
    title = models.CharField(max_length=120)
    description = models.TextField()

    def __str__(self) -> str:
        return self.title


class ProfileAchievement(models.Model):
    profile = models.ForeignKey(QuitProfile, on_delete=models.CASCADE)
    achievement = models.ForeignKey(Achievement, on_delete=models.CASCADE)
    unlocked_at = models.DateTimeField(default=timezone.now)

    class Meta:
        unique_together = ("profile", "achievement")


class CosmeticType(models.TextChoices):
    POT = "pot", "Pot"
    STICKER = "sticker", "Stiker"
    PET_SKIN = "pet_skin", "Skin Pet"


class UnlockableCosmetic(models.Model):
    name = models.CharField(max_length=80)
    cost_points = models.PositiveIntegerField(default=20)
    type = models.CharField(max_length=20, choices=CosmeticType.choices)
    asset_path = models.CharField(max_length=200, help_text="Static path, e.g., images/pots/pot1.svg")
    is_active = models.BooleanField(default=True)

    def __str__(self) -> str:
        return self.name


class Inventory(models.Model):
    profile = models.ForeignKey(QuitProfile, on_delete=models.CASCADE)
    item = models.ForeignKey(UnlockableCosmetic, on_delete=models.CASCADE)
    owned_at = models.DateTimeField(default=timezone.now)

    class Meta:
        unique_together = ("profile", "item")
