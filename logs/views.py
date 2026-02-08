from __future__ import annotations

import calendar
from collections import Counter
from datetime import date

from django.http import HttpRequest, HttpResponse
from django.shortcuts import render
from django.utils import timezone

from core.models import DailyLog


def logs_view(request: HttpRequest) -> HttpResponse:
    profile = request.quit_profile

    today = timezone.localdate()
    year = int(request.GET.get("y", today.year))
    month = int(request.GET.get("m", today.month))

    # Navigation helpers (prev/next month)
    if month <= 1:
        prev_m, prev_y = 12, year - 1
    else:
        prev_m, prev_y = month - 1, year

    if month >= 12:
        next_m, next_y = 1, year + 1
    else:
        next_m, next_y = month + 1, year

    first = date(year, month, 1)
    _, last_day = calendar.monthrange(year, month)
    last = date(year, month, last_day)

    logs = DailyLog.objects.filter(profile=profile, date__range=(first, last)).order_by("date")
    log_by_day = {l.date.day: l for l in logs}

    cal = calendar.Calendar(firstweekday=0)
    weeks = []
    for week in cal.monthdatescalendar(year, month):
        weeks.append(week)

    # Simple pattern detection
    triggers = [l.trigger_name.strip().lower() for l in logs if l.trigger_name.strip()]
    top_triggers = Counter(triggers).most_common(5)

    return render(
        request,
        "logs/logs.html",
        {
            "today": today,
            "year": year,
            "month": month,
            "prev_y": prev_y,
            "prev_m": prev_m,
            "next_y": next_y,
            "next_m": next_m,
            "weeks": weeks,
            "log_by_day": log_by_day,
            "top_triggers": top_triggers,
            "logs": logs,
        },
    )
