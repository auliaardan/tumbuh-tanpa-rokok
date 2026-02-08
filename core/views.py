from __future__ import annotations

from django.contrib import messages
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect, render
from django.template.loader import render_to_string
from django.utils import timezone

from core.content import COPING_CARDS_25
from core.forms import BaselineForm, CravingLogForm
from core.models import DailyLog
from core.services import ensure_today_log


def home(request: HttpRequest) -> HttpResponse:
    profile = request.quit_profile

    if request.method == "POST":
        form = BaselineForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, "Sip! Data awal tersimpan. Kamu bisa mulai Coach Mode kapan saja.")
            if request.POST.get("next") == "coach":
                return redirect("coach:start")
            return redirect("garden:dashboard")
    else:
        form = BaselineForm(instance=profile)

    return render(
        request,
        "core/home.html",
        {
            "form": form,
        },
    )


def craving_sos(request: HttpRequest) -> HttpResponse:
    profile = request.quit_profile
    today_log = ensure_today_log(profile)
    form = CravingLogForm(initial={"craving_level": today_log.craving_level, "trigger_name": today_log.trigger_name})

    return render(
        request,
        "core/sos.html",
        {
            "form": form,
            "cards": COPING_CARDS_25,
            "today_log": today_log,
        },
    )


def craving_log(request: HttpRequest) -> HttpResponse:
    profile = request.quit_profile
    form = CravingLogForm(request.POST)
    if form.is_valid():
        log = ensure_today_log(profile)
        log.craving_level = form.cleaned_data["craving_level"]
        log.trigger_name = form.cleaned_data.get("trigger_name", "")
        log.save(update_fields=["craving_level", "trigger_name", "updated_at"])
        profile.add_points_and_xp(points=2, xp=1)

        html = render_to_string("core/partials/_sos_stats.html", {"log": log, "profile": profile}, request=request)
        resp = HttpResponse(html)
        resp["HX-Trigger"] = "ttrToast"
        return resp

    return HttpResponse(render_to_string("core/partials/_sos_form.html", {"form": form}, request=request), status=400)


def withdrawal(request: HttpRequest) -> HttpResponse:
    return render(request, "core/withdrawal.html")
