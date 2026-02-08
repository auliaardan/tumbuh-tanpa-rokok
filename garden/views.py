from __future__ import annotations

from datetime import timedelta

from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, render
from django.template.loader import render_to_string
from django.utils import timezone

from core.forms import DailyCheckInForm
from core.services import apply_daily_checkin, ensure_today_log, recovery_message
from garden.models import ProfileAchievement, Quest, QuestCompletion
from garden.services import daily_quests_for, is_completed, recovery_quests_for, toggle_completion, weekly_quests_for


def dashboard(request: HttpRequest) -> HttpResponse:
    profile = request.quit_profile
    today = timezone.localdate()
    log = ensure_today_log(profile)
    form = DailyCheckInForm(instance=log)

    daily_quests = daily_quests_for(profile, today)
    weekly_quests = weekly_quests_for(profile, today)
    show_recovery = bool(profile.last_slip_date and profile.last_slip_date >= (today - timedelta(days=1))) or profile.is_wilted()
    recovery_quests = recovery_quests_for(profile, today) if show_recovery else []

    
    completed_quest_ids = set(QuestCompletion.objects.filter(profile=profile, date=today, completed_at__isnull=False).values_list("quest_id", flat=True))

    achievements = ProfileAchievement.objects.filter(profile=profile).select_related("achievement").order_by("-unlocked_at")[:12]

    return render(
        request,
        "garden/dashboard.html",
        {
            "log": log,
            "form": form,
            "daily_quests": daily_quests,
            "weekly_quests": weekly_quests,
            "recovery_quests": recovery_quests,
            "show_recovery": show_recovery,
            "recovery_message": recovery_message(profile) if show_recovery else "",
            "achievements": achievements,
            "today": today,
            "completed_quest_ids": completed_quest_ids,
        },
    )


def checkin_submit(request: HttpRequest) -> HttpResponse:
    profile = request.quit_profile
    log = ensure_today_log(profile)
    form = DailyCheckInForm(request.POST, instance=log)
    if form.is_valid():
        log = form.save(commit=False)
        log.profile = profile
        log.date = timezone.localdate()
        log.save()

        flags = apply_daily_checkin(profile, log)

        html = render_to_string(
            "garden/partials/_dashboard_stats.html",
            {
                "profile": profile,
                "log": log,
                "flags": flags,
            },
            request=request,
        )
        resp = HttpResponse(html)
        if flags.get("confetti"):
            resp["HX-Trigger"] = "ttrConfetti"
        return resp

    html = render_to_string("garden/partials/_checkin_form.html", {"form": form}, request=request)
    return HttpResponse(html, status=400)


def quest_toggle(request: HttpRequest, quest_id: int) -> HttpResponse:
    profile = request.quit_profile
    quest = get_object_or_404(Quest, pk=quest_id)
    qc = toggle_completion(profile, quest)
    today = timezone.localdate()

    html = render_to_string(
        "garden/partials/_quest_row.html",
        {
            "quest": quest,
            "completed_ids": {quest.id} if qc.completed_at else set(),
            "today": today,
        },
        request=request,
    )
    return HttpResponse(html)


def shop(request: HttpRequest) -> HttpResponse:
    profile = request.quit_profile
    from garden.models import Inventory, UnlockableCosmetic

    items = UnlockableCosmetic.objects.filter(is_active=True).order_by("type", "cost_points", "id")
    owned = set(Inventory.objects.filter(profile=profile).values_list("item_id", flat=True))
    return render(request, "garden/shop.html", {"items": items, "owned": owned})


def buy_item(request: HttpRequest, item_id: int) -> HttpResponse:
    profile = request.quit_profile
    from garden.models import Inventory, UnlockableCosmetic

    item = get_object_or_404(UnlockableCosmetic, pk=item_id, is_active=True)
    owned = Inventory.objects.filter(profile=profile, item=item).exists()

    if not owned and profile.embun_points >= item.cost_points:
        Inventory.objects.create(profile=profile, item=item)
        profile.add_points_and_xp(points=-item.cost_points, xp=0)

    items = UnlockableCosmetic.objects.filter(is_active=True).order_by("type", "cost_points", "id")
    owned_ids = set(Inventory.objects.filter(profile=profile).values_list("item_id", flat=True))
    html = render_to_string("garden/partials/_shop_list.html", {"items": items, "owned": owned_ids}, request=request)
    return HttpResponse(html)
