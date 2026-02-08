from __future__ import annotations

import uuid
from datetime import timedelta

from django.conf import settings
from django.contrib.auth.models import User
from django.db import models
from django.db.models import Sum
from django.utils import timezone


class StreakMode(models.TextChoices):
    STRICT = "strict", "Strict (reset ke 0)"
    GENTLE = "gentle", "Gentle (catat slip, pulih lagi)"


class PlantStage(models.TextChoices):
    SEED = "seed", "Seed"
    SPROUT = "sprout", "Sprout"
    LEAFY = "leafy", "Leafy"
    BLOOMING = "blooming", "Blooming"
    STRONG_TREE = "strong_tree", "Strong Tree"


PLANT_STAGE_THRESHOLDS = [
    (PlantStage.SEED, 0),
    (PlantStage.SPROUT, 15),
    (PlantStage.LEAFY, 35),
    (PlantStage.BLOOMING, 70),
    (PlantStage.STRONG_TREE, 120),
]


def stage_for_xp(xp: int) -> str:
    current = PlantStage.SEED
    for stage, threshold in PLANT_STAGE_THRESHOLDS:
        if xp >= threshold:
            current = stage
    return current


class QuitProfile(models.Model):
    """Per-progres pengguna.

    - Bisa terkait user (login) atau guest (guest_key di session).
    - Menyimpan informasi baseline & progres (bukan rekam medis).
    """

    user = models.OneToOneField(User, null=True, blank=True, on_delete=models.CASCADE)
    guest_key = models.UUIDField(null=True, blank=True, unique=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    baseline_cigarettes_per_day = models.PositiveIntegerField(default=10)
    cost_per_pack = models.PositiveIntegerField(default=30000, help_text="Rupiah")
    cigs_per_pack = models.PositiveIntegerField(default=settings.TTR_DEFAULT_CIGS_PER_PACK)

    readiness_score = models.PositiveSmallIntegerField(default=5)
    time_to_first_cig_minutes = models.PositiveIntegerField(default=60)

    quit_date = models.DateField(null=True, blank=True)
    preferred_support = models.CharField(max_length=200, blank=True)

    # Gamification
    growth_xp = models.PositiveIntegerField(default=0)
    embun_points = models.PositiveIntegerField(default=0)
    stage = models.CharField(max_length=20, choices=PlantStage.choices, default=PlantStage.SEED)

    current_streak = models.PositiveIntegerField(default=0)
    best_streak = models.PositiveIntegerField(default=0)
    streak_mode = models.CharField(max_length=10, choices=StreakMode.choices, default=StreakMode.GENTLE)

    wilted_until = models.DateTimeField(null=True, blank=True)
    last_slip_date = models.DateField(null=True, blank=True)

    quit_passport = models.JSONField(default=dict, blank=True)

    def __str__(self) -> str:
        return f"QuitProfile({self.pk})"

    @property
    def is_guest(self) -> bool:
        return self.user_id is None

    @property
    def cost_per_cig(self) -> float:
        if self.cigs_per_pack <= 0:
            return 0.0
        return float(self.cost_per_pack) / float(self.cigs_per_pack)

    def cigarettes_avoided_estimate(self) -> int:
        logs = DailyLog.objects.filter(profile=self)
        if not logs.exists():
            return 0
        baseline_total = self.baseline_cigarettes_per_day * logs.count()
        smoked_total = logs.aggregate(s=Sum("cigarettes_count"))["s"] or 0
        return int(max(0, baseline_total - smoked_total))

    def money_saved_estimate(self) -> int:
        return int(round(self.cigarettes_avoided_estimate() * self.cost_per_cig))

    def is_wilted(self) -> bool:
        return bool(self.wilted_until and timezone.now() < self.wilted_until)

    def set_wilted(self, hours: int | None = None) -> None:
        hours = int(hours or settings.TTR_WILT_HOURS_DEFAULT)
        self.wilted_until = timezone.now() + timedelta(hours=hours)

    def add_points_and_xp(self, points: int, xp: int | None = None) -> None:
        points = int(points)
        xp = int(points if xp is None else xp)
        self.embun_points = max(0, self.embun_points + points)
        self.growth_xp = max(0, self.growth_xp + xp)
        self.stage = stage_for_xp(self.growth_xp)
        self.save(update_fields=["embun_points", "growth_xp", "stage", "updated_at"])


class TriggerCategory(models.TextChoices):
    TEMPAT = "tempat", "Tempat"
    ORANG = "orang", "Orang"
    EMOSI = "emosi", "Emosi"
    KEBIASAAN = "kebiasaan", "Kebiasaan"
    LAINNYA = "lainnya", "Lainnya"


class Trigger(models.Model):
    profile = models.ForeignKey(QuitProfile, on_delete=models.CASCADE)
    name = models.CharField(max_length=80)
    category = models.CharField(max_length=20, choices=TriggerCategory.choices, default=TriggerCategory.KEBIASAAN)
    coping_plan = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self) -> str:
        return self.name


class Mood(models.TextChoices):
    SENANG = "senang", "Senang"
    NETRAL = "netral", "Netral"
    CEMAS = "cemas", "Cemas"
    MARAH = "marah", "Marah"
    SEDIH = "sedih", "Sedih"


class DailyLog(models.Model):
    profile = models.ForeignKey(QuitProfile, on_delete=models.CASCADE)
    date = models.DateField(default=timezone.localdate)

    smoked = models.BooleanField(default=False)
    cigarettes_count = models.PositiveIntegerField(default=0)

    craving_level = models.PositiveSmallIntegerField(default=0)
    mood = models.CharField(max_length=10, choices=Mood.choices, default=Mood.NETRAL)
    sleep_quality = models.PositiveSmallIntegerField(default=3, help_text="1 buruk – 5 sangat baik")

    trigger_name = models.CharField(max_length=80, blank=True)
    notes = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ("profile", "date")
        ordering = ["-date"]

    def __str__(self) -> str:
        return f"{self.profile_id} {self.date}"


def new_guest_profile() -> QuitProfile:
    return QuitProfile.objects.create(guest_key=uuid.uuid4())
