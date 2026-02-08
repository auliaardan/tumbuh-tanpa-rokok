from __future__ import annotations

from django.utils import timezone

from core.content import tip_of_the_day


HELP_CONTACTS = {
    "quitline": {
        "label": "Quitline Berhenti Merokok",
        "phone": "0-800-177-6565",
        "hours": "Senin-Sabtu 08.00-16.00 WIB",
    },
    "quitina": {
        "label": "Quitina",
        "whatsapp": "0821-2590-0597 (jam kantor)",
        "telegram": "@Quitina_bot",
        "p2ptm": "p2ptm.kemkes.go.id",
    },
}


def app_context(request):
    """Global template context."""
    profile = getattr(request, "quit_profile", None)
    return {
        "ttr_profile": profile,
        "ttr_tip_of_day": tip_of_the_day(timezone.localdate()),
        "ttr_help": HELP_CONTACTS,
    }
