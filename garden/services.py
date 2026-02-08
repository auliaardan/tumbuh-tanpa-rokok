from __future__ import annotations

from dataclasses import dataclass
from datetime import date

from django.db import transaction
from django.utils import timezone

from core.models import QuitProfile
from garden.models import Achievement, ProfileAchievement, Quest, QuestCompletion, QuestType


def _deterministic_pick(qs, n: int, seed: int):
    items = list(qs.order_by("id"))
    if not items:
        return []
    out = []
    idx = seed % len(items)
    for _ in range(min(n, len(items))):
        out.append(items[idx])
        idx = (idx + 1) % len(items)
    return out


def daily_quests_for(profile: QuitProfile, d: date | None = None):
    if d is None:
        d = timezone.localdate()
    return _deterministic_pick(Quest.objects.filter(is_active=True, type=QuestType.DAILY), 3, d.toordinal() + profile.id)


def weekly_quests_for(profile: QuitProfile, d: date | None = None):
    if d is None:
        d = timezone.localdate()
    iso_year, iso_week, _ = d.isocalendar()
    seed = iso_year * 100 + iso_week + profile.id
    return _deterministic_pick(Quest.objects.filter(is_active=True, type=QuestType.WEEKLY), 2, seed)


def recovery_quests_for(profile: QuitProfile, d: date | None = None):
    if d is None:
        d = timezone.localdate()
    seed = (profile.last_slip_date.toordinal() if profile.last_slip_date else d.toordinal()) + profile.id
    return _deterministic_pick(Quest.objects.filter(is_active=True, type=QuestType.RECOVERY), 3, seed)


def is_completed(profile: QuitProfile, quest: Quest, d: date) -> bool:
    return QuestCompletion.objects.filter(profile=profile, quest=quest, date=d, completed_at__isnull=False).exists()


@transaction.atomic
def toggle_completion(profile: QuitProfile, quest: Quest, d: date | None = None) -> QuestCompletion:
    if d is None:
        d = timezone.localdate()
    qc, _ = QuestCompletion.objects.get_or_create(profile=profile, quest=quest, date=d)
    if qc.completed_at:
        qc.completed_at = None
        qc.save(update_fields=["completed_at"])
        profile.add_points_and_xp(points=-quest.points, xp=-quest.points)
    else:
        qc.completed_at = timezone.now()
        qc.save(update_fields=["completed_at"])
        profile.add_points_and_xp(points=quest.points, xp=quest.points)
        maybe_unlock_achievements(profile)
    return qc


def maybe_unlock_achievements(profile: QuitProfile) -> None:
    """Unlock milestone achievements if defined in DB."""
    milestone_map = {
        1: "milestone_24h",
        2: "milestone_48h",
        7: "milestone_7d",
        14: "milestone_14d",
        30: "milestone_30d",
        90: "milestone_90d",
        180: "milestone_180d",
        365: "milestone_365d",
    }
    code = milestone_map.get(profile.current_streak)
    if code:
        try:
            ach = Achievement.objects.get(code=code)
            ProfileAchievement.objects.get_or_create(profile=profile, achievement=ach)
        except Achievement.DoesNotExist:
            pass

    # Educational health timeline badges (general, non-absolute)
    health_map = {
        2: "health_taste_smell",
        7: "health_breathing",
        14: "health_circulation",
        30: "health_cough_change",
    }
    hcode = health_map.get(profile.current_streak)
    if hcode:
        try:
            ach = Achievement.objects.get(code=hcode)
            ProfileAchievement.objects.get_or_create(profile=profile, achievement=ach)
        except Achievement.DoesNotExist:
            pass

    # Money saved badges (rough)
    saved = profile.money_saved_estimate()
    money_codes = [
        (100_000, "money_100k"),
        (250_000, "money_250k"),
        (500_000, "money_500k"),
        (1_000_000, "money_1jt"),
    ]
    for threshold, mcode in money_codes:
        if saved >= threshold:
            try:
                ach = Achievement.objects.get(code=mcode)
                ProfileAchievement.objects.get_or_create(profile=profile, achievement=ach)
            except Achievement.DoesNotExist:
                continue
