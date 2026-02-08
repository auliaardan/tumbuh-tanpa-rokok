from __future__ import annotations

from django.utils.deprecation import MiddlewareMixin

from core.models import QuitProfile
from core.services import get_or_create_profile_for_request


class QuitProfileMiddleware(MiddlewareMixin):
    """Attach request.quit_profile for both guest and authenticated users."""

    def process_request(self, request):
        request.quit_profile = get_or_create_profile_for_request(request)
        return None
