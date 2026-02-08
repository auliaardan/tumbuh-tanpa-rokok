from __future__ import annotations

from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, render
from django.template.loader import render_to_string

from learn.models import LearnModule, ModuleCompletion, QuizQuestion


def hub(request: HttpRequest) -> HttpResponse:
    profile = request.quit_profile
    modules = LearnModule.objects.filter(is_active=True).order_by("id")
    completed_ids = set(ModuleCompletion.objects.filter(profile=profile).values_list("module_id", flat=True))
    return render(request, "learn/hub.html", {"modules": modules, "completed_ids": completed_ids})


def module_detail(request: HttpRequest, slug: str) -> HttpResponse:
    profile = request.quit_profile
    module = get_object_or_404(LearnModule, slug=slug, is_active=True)
    questions = QuizQuestion.objects.filter(module=module).order_by("id")
    completed = ModuleCompletion.objects.filter(profile=profile, module=module).exists()
    return render(
        request,
        "learn/module.html",
        {"module": module, "questions": questions, "completed": completed},
    )


def quiz_submit(request: HttpRequest, slug: str) -> HttpResponse:
    profile = request.quit_profile
    module = get_object_or_404(LearnModule, slug=slug, is_active=True)
    questions = list(QuizQuestion.objects.filter(module=module).order_by("id"))

    correct = 0
    items = []
    for q in questions:
        key = f"q{q.id}"
        try:
            choice = int(request.POST.get(key, "-1"))
        except ValueError:
            choice = -1
        items.append({"q": q, "chosen": choice, "correct_text": (q.options[q.correct_index] if q.options and q.correct_index < len(q.options) else "")})
        if choice == q.correct_index:
            correct += 1

    passed = correct == len(questions) and len(questions) > 0

    if passed and not ModuleCompletion.objects.filter(profile=profile, module=module).exists():
        ModuleCompletion.objects.create(profile=profile, module=module)
        profile.add_points_and_xp(points=module.points, xp=module.points)

    html = render_to_string(
        "learn/partials/_quiz_result.html",
        {"module": module, "items": items, "correct": correct, "passed": passed},
        request=request,
    )
    return HttpResponse(html)
