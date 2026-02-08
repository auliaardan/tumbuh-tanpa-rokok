from __future__ import annotations

import uuid
from dataclasses import dataclass
from datetime import date, timedelta

from django.conf import settings
from django.contrib.auth.models import User
from django.db import transaction
from django.utils import timezone

from core.content import RECOVERY_MESSAGES_10
from core.models import DailyLog, QuitProfile, StreakMode, stage_for_xp


SESSION_GUEST_KEY = "ttr_guest_key"


def get_or_create_profile_for_request(request) -> QuitProfile:
    """Return a QuitProfile for the current request.

    - Authenticated users get a persistent profile linked to User.
    - Guests get a profile keyed by a UUID stored in session.
    - If a user logs in while having a guest profile, we attach it to the user if they don't have one.
    """
    user: User | None = request.user if getattr(request, "user", None) and request.user.is_authenticated else None

    if user:
        profile, created = QuitProfile.objects.get_or_create(user=user)
        # Merge guest -> user if needed
        guest_key = request.session.get(SESSION_GUEST_KEY)
        if guest_key and created:
            try:
                guest_profile = QuitProfile.objects.get(guest_key=guest_key)
            except QuitProfile.DoesNotExist:
                guest_profile = None
            if guest_profile and guest_profile.user_id is None:
                guest_profile.user = user
                guest_profile.guest_key = None
                guest_profile.save(update_fields=["user", "guest_key", "updated_at"])
                request.session.pop(SESSION_GUEST_KEY, None)
                profile = guest_profile
        return profile

    # Guest
    guest_key = request.session.get(SESSION_GUEST_KEY)
    if guest_key:
        try:
            return QuitProfile.objects.get(guest_key=guest_key)
        except QuitProfile.DoesNotExist:
            pass

    profile = QuitProfile.objects.create(guest_key=uuid.uuid4())
    request.session[SESSION_GUEST_KEY] = str(profile.guest_key)
    return profile


def ensure_today_log(profile: QuitProfile) -> DailyLog:
    return DailyLog.objects.get_or_create(profile=profile, date=timezone.localdate())[0]


def calculate_streak(profile: QuitProfile, end_date: date | None = None) -> int:
    """Consecutive days ending at end_date with smoked=False, without gaps.

    We treat missing days as a break (safer/clearer for a check-in based app).
    """
    if end_date is None:
        end_date = timezone.localdate()

    logs = list(
        DailyLog.objects.filter(profile=profile, date__lte=end_date).order_by("-date").values("date", "smoked")
    )
    if not logs:
        return 0

    streak = 0
    expected = end_date
    for row in logs:
        if row["date"] != expected:
            break
        if row["smoked"]:
            break
        streak += 1
        expected = expected - timedelta(days=1)

    return streak


def wilt_duration_hours(cigarettes_count: int, baseline: int) -> int:
    """24–72h default: heavier slip -> longer wilt."""
    default = int(getattr(settings, "TTR_WILT_HOURS_DEFAULT", 48))
    if baseline <= 0:
        return default
    ratio = cigarettes_count / float(baseline)
    if ratio <= 0.3:
        return 24
    if ratio <= 0.7:
        return default
    return 72


@transaction.atomic
def apply_daily_checkin(profile: QuitProfile, log: DailyLog, *, completed: bool = True) -> dict:
    """Update profile based on a submitted DailyLog (check-in).

    Returns a dict with UX flags (milestone/confetti, recovery_prompt).
    """
    flags: dict = {
        "confetti": False,
        "milestone_code": None,
        "recovery_prompt": False,
    }

    # Baseline points for showing up
    if completed:
        profile.add_points_and_xp(points=5, xp=5)

    # Update streak
    new_streak = calculate_streak(profile, end_date=log.date)
    previous_best = profile.best_streak

    profile.current_streak = new_streak
    profile.best_streak = max(previous_best, new_streak)

    if log.smoked:
        # Honesty still counts
        profile.add_points_and_xp(points=2, xp=0)
        profile.last_slip_date = log.date
        hours = wilt_duration_hours(log.cigarettes_count, profile.baseline_cigarettes_per_day)
        profile.wilted_until = timezone.now() + timedelta(hours=hours)
        profile.current_streak = 0
        if profile.streak_mode == StreakMode.STRICT:
            # Strict mode: we still keep best_streak record, but the “current streak” resets.
            pass
        flags["recovery_prompt"] = True
    else:
        # Bonus for smoke-free day
        streak_bonus = min(10, max(0, profile.current_streak))
        profile.add_points_and_xp(points=5 + streak_bonus, xp=3 + streak_bonus)

    profile.stage = stage_for_xp(profile.growth_xp)
    profile.save(
        update_fields=[
            "current_streak",
            "best_streak",
            "last_slip_date",
            "wilted_until",
            "stage",
            "updated_at",
        ]
    )


    # Unlock achievements (milestones/health/money) if the garden app is installed.
    try:
        from garden.services import maybe_unlock_achievements
        maybe_unlock_achievements(profile)
    except Exception:
        pass

    # Milestone confetti (simple rule: when streak hits 1/2/7/14/30/90/180/365)
    milestones = {1: "24h", 2: "48h", 7: "7d", 14: "14d", 30: "30d", 90: "90d", 180: "180d", 365: "365d"}
    if not log.smoked and profile.current_streak in milestones:
        flags["confetti"] = True
        flags["milestone_code"] = milestones[profile.current_streak]

    return flags


def recovery_message(profile: QuitProfile) -> str:
    # Deterministic-ish pick
    seed = (profile.last_slip_date.toordinal() if profile.last_slip_date else timezone.localdate().toordinal())
    return RECOVERY_MESSAGES_10[seed % len(RECOVERY_MESSAGES_10)]
