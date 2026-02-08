from __future__ import annotations

from datetime import date

from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.template.loader import render_to_string
from django.utils import timezone

from coach.flow import build_steps
from core.models import Trigger, TriggerCategory

SESSION_COACH_INDEX = "ttr_coach_index"

# Static choices used in the Coach templates.
# Kept in Python (not in-template string splitting) to avoid template syntax issues.
WHY_VALUES_OPTIONS = [
    "Keluarga",
    "Kesehatan",
    "Uang",
    "Olahraga/napas",
    "Contoh untuk anak",
    "Bebas bau rokok",
    "Ibadah/ketenangan",
    "Produktivitas",
]


def start(request: HttpRequest) -> HttpResponse:
    """Start/reset the Coach Mode wizard."""
    request.session[SESSION_COACH_INDEX] = 0
    return render(request, "coach/wizard.html")


def _get_steps(request: HttpRequest):
    profile = request.quit_profile
    return build_steps(profile.readiness_score)


def current_step(request: HttpRequest) -> HttpResponse:
    """HTMX: render the current step partial."""
    profile = request.quit_profile
    steps = _get_steps(request)
    idx = int(request.session.get(SESSION_COACH_INDEX, 0))
    idx = max(0, min(idx, len(steps) - 1))
    step = steps[idx]

    ctx = {
        "profile": profile,
        "steps": steps,
        "idx": idx,
        "step": step,
        "passport": profile.quit_passport or {},
        "triggers": Trigger.objects.filter(profile=profile, is_active=True).order_by("id"),
        "categories": TriggerCategory.choices,
        "why_values_options": WHY_VALUES_OPTIONS,
    }
    return HttpResponse(render_to_string(f"coach/partials/step_{step.key}.html", ctx, request=request))


def submit(request: HttpRequest) -> HttpResponse:
    """HTMX: submit data for current step, then advance."""
    profile = request.quit_profile
    steps = _get_steps(request)
    idx = int(request.session.get(SESSION_COACH_INDEX, 0))
    idx = max(0, min(idx, len(steps) - 1))
    step = steps[idx]

    passport = profile.quit_passport or {}

    # Minimal validation per step (keep UX friendly)
    if step.key == "why":
        passport["why"] = {
            "values": request.POST.getlist("values"),
            "reasons": (request.POST.get("reasons") or "").strip(),
        }
    elif step.key == "assess":
        try:
            readiness = int(request.POST.get("readiness_score", profile.readiness_score))
            readiness = max(0, min(10, readiness))
            profile.readiness_score = readiness
            profile.save(update_fields=["readiness_score", "updated_at"])
        except ValueError:
            pass
        passport["assess"] = {
            "decision": request.POST.get("decision") or "",
        }
    elif step.key.startswith("5r_"):
        passport[step.key] = {
            "answer": (request.POST.get("answer") or "").strip(),
        }
    elif step.key == "quit_date":
        quit_date_str = (request.POST.get("quit_date") or "").strip()
        if quit_date_str:
            try:
                qd = date.fromisoformat(quit_date_str)
                profile.quit_date = qd
                profile.save(update_fields=["quit_date", "updated_at"])
            except ValueError:
                pass
        passport["quit_date"] = {
            "quit_date": quit_date_str,
            "plan_a": (request.POST.get("plan_a") or "").strip(),
            "plan_b": (request.POST.get("plan_b") or "").strip(),
        }
    elif step.key == "triggers":
        passport["triggers"] = {
            "note": (request.POST.get("note") or "").strip(),
        }
    elif step.key == "support":
        passport["support"] = {
            "buddy": (request.POST.get("buddy") or "").strip(),
            "family": (request.POST.get("family") or "").strip(),
            "support_plan": (request.POST.get("support_plan") or "").strip(),
        }
    elif step.key == "meds":
        passport["meds"] = {
            "interest": request.POST.get("interest") or "",
            "notes": (request.POST.get("notes") or "").strip(),
        }
    elif step.key == "passport":
        passport["arrange"] = {
            "checkin_time": request.POST.get("checkin_time") or "",
            "followup": request.POST.get("followup") or "",
        }

    profile.quit_passport = passport
    profile.save(update_fields=["quit_passport", "updated_at"])

    # Rebuild steps in case readiness changed
    steps = build_steps(profile.readiness_score)
    request.session[SESSION_COACH_INDEX] = min(idx + 1, len(steps) - 1)

    # If last step, show passport
    if steps[request.session[SESSION_COACH_INDEX]].key == "passport":
        request.session[SESSION_COACH_INDEX] = len(steps) - 1

    return current_step(request)


def add_trigger(request: HttpRequest) -> HttpResponse:
    """HTMX: add a trigger row in Coach Mode."""
    profile = request.quit_profile
    name = (request.POST.get("name") or "").strip()
    category = request.POST.get("category") or TriggerCategory.KEBIASAAN
    coping_plan = (request.POST.get("coping_plan") or "").strip()

    if name:
        Trigger.objects.create(profile=profile, name=name[:80], category=category, coping_plan=coping_plan)

    triggers = Trigger.objects.filter(profile=profile, is_active=True).order_by("id")
    ctx = {"triggers": triggers}
    return HttpResponse(render_to_string("coach/partials/_trigger_list.html", ctx, request=request))


def delete_trigger(request: HttpRequest, trigger_id: int) -> HttpResponse:
    profile = request.quit_profile
    t = get_object_or_404(Trigger, pk=trigger_id, profile=profile)
    t.is_active = False
    t.save(update_fields=["is_active"])

    triggers = Trigger.objects.filter(profile=profile, is_active=True).order_by("id")
    return HttpResponse(render_to_string("coach/partials/_trigger_list.html", {"triggers": triggers}, request=request))


def passport_print(request: HttpRequest) -> HttpResponse:
    profile = request.quit_profile
    return render(
        request,
        "coach/passport_print.html",
        {
            "profile": profile,
            "passport": profile.quit_passport or {},
            "triggers": Trigger.objects.filter(profile=profile, is_active=True).order_by("id"),
        },
    )
