from __future__ import annotations

from django import forms
from django.utils import timezone

from core.models import DailyLog, Mood, QuitProfile


class BaselineForm(forms.ModelForm):
    class Meta:
        model = QuitProfile
        fields = [
            "baseline_cigarettes_per_day",
            "cost_per_pack",
            "cigs_per_pack",
            "readiness_score",
            "time_to_first_cig_minutes",
        ]
        widgets = {
            "baseline_cigarettes_per_day": forms.NumberInput(attrs={"class": "form-control", "min": 0, "step": 1}),
            "cost_per_pack": forms.NumberInput(attrs={"class": "form-control", "min": 0, "step": 1000}),
            "cigs_per_pack": forms.NumberInput(attrs={"class": "form-control", "min": 1, "step": 1}),
            "time_to_first_cig_minutes": forms.NumberInput(attrs={"class": "form-control", "min": 0, "step": 1}),
            "readiness_score": forms.NumberInput(attrs={"min": 0, "max": 10, "step": 1, "class": "form-control"}),
        }


class DailyCheckInForm(forms.ModelForm):
    class Meta:
        model = DailyLog
        fields = ["smoked", "cigarettes_count", "craving_level", "mood", "sleep_quality", "notes"]
        widgets = {
            "notes": forms.Textarea(attrs={"rows": 2}),
            "craving_level": forms.NumberInput(attrs={"min": 0, "max": 10, "step": 1}),
            "sleep_quality": forms.NumberInput(attrs={"min": 1, "max": 5, "step": 1}),
            "mood": forms.Select(attrs={"class": "form-select"}),
        }

    def clean(self):
        cleaned = super().clean()
        smoked = cleaned.get("smoked")
        c = cleaned.get("cigarettes_count") or 0
        if not smoked:
            cleaned["cigarettes_count"] = 0
        else:
            if c <= 0:
                self.add_error("cigarettes_count", "Kalau sempat merokok, isi perkiraan jumlahnya ya.")
        return cleaned


class CravingLogForm(forms.Form):
    craving_level = forms.IntegerField(min_value=0, max_value=10)
    trigger_name = forms.CharField(max_length=80, required=False)
