from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Step:
    key: str
    title: str


BASE_STEPS = [
    Step("why", "Mengapa kamu ingin berhenti?"),
    Step("assess", "Kesiapan & keputusan"),
]

FIVE_R_STEPS = [
    Step("5r_relevance", "5R: Relevance"),
    Step("5r_risks", "5R: Risks"),
    Step("5r_rewards", "5R: Rewards"),
    Step("5r_roadblocks", "5R: Roadblocks"),
    Step("5r_repetition", "5R: Repetition"),
]

PLAN_STEPS = [
    Step("quit_date", "Tanggal berhenti + Plan A/Plan B"),
    Step("triggers", "Pemicu & rencana coping"),
    Step("support", "Dukungan & akuntabilitas"),
    Step("meds", "Edukasi obat (opsional)"),
    Step("passport", "My Quit Passport"),
]


def build_steps(readiness_score: int) -> list[Step]:
    steps = [*BASE_STEPS]
    if readiness_score < 7:
        steps += FIVE_R_STEPS
    steps += PLAN_STEPS
    return steps
