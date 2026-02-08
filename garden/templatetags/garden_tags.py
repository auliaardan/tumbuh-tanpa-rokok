from __future__ import annotations

from dataclasses import dataclass

from django import template

from core.models import PLANT_STAGE_THRESHOLDS, PlantStage

register = template.Library()


@dataclass(frozen=True)
class StageProgress:
    percent: int
    next_xp: int


@register.filter
def stage_progress(profile) -> StageProgress:
    xp = int(getattr(profile, "growth_xp", 0))
    stage = getattr(profile, "stage", PlantStage.SEED)

    thresholds = sorted(PLANT_STAGE_THRESHOLDS, key=lambda x: x[1])
    current_th = 0
    next_th = None
    for st, th in thresholds:
        if st == stage:
            current_th = th
        if th > xp and next_th is None:
            next_th = th
    if next_th is None:
        return StageProgress(percent=100, next_xp=xp)

    span = max(1, next_th - current_th)
    progress = max(0, min(span, xp - current_th))
    percent = int(round((progress / span) * 100))
    return StageProgress(percent=percent, next_xp=next_th)
