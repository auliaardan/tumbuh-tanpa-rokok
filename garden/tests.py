from __future__ import annotations

from datetime import timedelta

from django.contrib.auth.models import User
from django.test import Client, TestCase
from django.urls import reverse
from django.utils import timezone

from core.models import DailyLog, PlantStage, QuitProfile
from core.services import calculate_streak, ensure_today_log
from garden.models import Quest, QuestCompletion, QuestType


class StreakTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="u", password="p")
        self.client = Client()
        self.client.login(username="u", password="p")
        self.profile = QuitProfile.objects.create(user=self.user)

    def test_streak_counts_consecutive_smoke_free_days(self):
        today = timezone.localdate()
        for i in range(3):
            d = today - timedelta(days=i)
            DailyLog.objects.create(profile=self.profile, date=d, smoked=False, cigarettes_count=0)
        self.assertEqual(calculate_streak(self.profile, today), 3)

    def test_streak_breaks_on_gap(self):
        today = timezone.localdate()
        DailyLog.objects.create(profile=self.profile, date=today, smoked=False)
        DailyLog.objects.create(profile=self.profile, date=today - timedelta(days=2), smoked=False)
        self.assertEqual(calculate_streak(self.profile, today), 1)


class QuestEndpointTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="u", password="p")
        self.client = Client()
        self.client.login(username="u", password="p")
        self.profile = QuitProfile.objects.create(user=self.user)
        self.quest = Quest.objects.create(title="Jalan 10 menit", type=QuestType.DAILY, points=8)

    def test_toggle_quest_completion_awards_points(self):
        url = reverse("garden:quest_toggle", args=[self.quest.id])
        r1 = self.client.post(url)
        self.assertEqual(r1.status_code, 200)
        self.profile.refresh_from_db()
        self.assertGreaterEqual(self.profile.embun_points, 8)
        self.assertTrue(
            QuestCompletion.objects.filter(profile=self.profile, quest=self.quest, completed_at__isnull=False).exists()
        )

        r2 = self.client.post(url)
        self.assertEqual(r2.status_code, 200)
        self.profile.refresh_from_db()
        self.assertTrue(
            QuestCompletion.objects.filter(profile=self.profile, quest=self.quest, completed_at__isnull=True).exists()
        )


class PlantStageTests(TestCase):
    def test_stage_transitions_follow_xp(self):
        p = QuitProfile.objects.create(guest_key=None)
        self.assertEqual(p.stage, PlantStage.SEED)
        p.add_points_and_xp(points=0, xp=20)
        p.refresh_from_db()
        self.assertIn(p.stage, [PlantStage.SPROUT, PlantStage.LEAFY])
        p.add_points_and_xp(points=0, xp=200)
        p.refresh_from_db()
        self.assertEqual(p.stage, PlantStage.STRONG_TREE)
