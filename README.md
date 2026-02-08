# TumbuhTanpaRokok 🌱
Gamified Indonesian smoking cessation web app (Django + Templates + Bootstrap 5 + HTMX).

## Fitur inti
- **Coach Mode** wizard berbasis template (bukan LLM) mengikuti kerangka **5A + 5R**.
- **Taman Saya**: tanaman virtual (Seed → Sprout → Leafy → Blooming → Strong Tree), quests, streak, Embun Points.
- **Slip aman**: tanaman tidak mati; layu 24–72 jam & bisa pulih lewat Recovery Quests.
- **Craving SOS**: napas kotak 1 menit, urge surfing, distraction cards, mini-game bubble pop 20 detik, log craving tanpa reload.
- **Withdrawal & Side Effects**: timeline umum + red flags.
- **Learn Hub**: modul 3–5 menit + kuis, hadiah poin.
- **Logs**: kalender check-ins/slips + deteksi pemicu terbanyak.
- **Guest mode** (default) + opsional login (Django auth) untuk menyimpan progres.

> **Disclaimer:** Aplikasi ini edukasi & dukungan perilaku, bukan nasihat medis.

---

## Stack
- Backend: Django (5.2 LTS)
- Frontend: Django templates + **HTMX** + Bootstrap 5
- DB: SQLite (dev) / PostgreSQL (prod-ready)
- Deploy: Docker Compose (web+db)

---

## Menjalankan secara lokal (virtualenv)
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python manage.py migrate
python manage.py seed
python manage.py runserver
```
Buka `http://127.0.0.1:8000/`.

## Menjalankan dengan Docker Compose
```bash
cp .env.example .env
docker compose up --build
```
Buka `http://127.0.0.1:8000/`.

## Seed data
Jalankan:
```bash
python manage.py seed
```
Ini mengisi quests, achievements, cosmetics, dan Learn Hub (modul+kuis).

---

## Deployment notes (ringkas)
- Set `DJANGO_SETTINGS_MODULE=tumbuh_tanpa_rokok.settings.prod`
- Set `DJANGO_SECRET_KEY`, `DJANGO_ALLOWED_HOSTS`, `DJANGO_CSRF_TRUSTED_ORIGINS`
- Set `DATABASE_URL` ke Postgres managed
- Jalankan:
```bash
python manage.py migrate
python manage.py collectstatic
gunicorn tumbuh_tanpa_rokok.wsgi:application --bind 0.0.0.0:8000
```

---

## Struktur app Django
- `core`: home, SOS, withdrawal, shared models (QuitProfile, DailyLog, Trigger), middleware guest-mode
- `coach`: wizard 5A+5R, trigger planner, Quit Passport print
- `garden`: dashboard, plant rendering, quests, achievements, cosmetics & inventory
- `learn`: micro-learning modules + quiz & points
- `logs`: calendar & pattern detection

---

## Safety & signposting (Indonesia)
Di Home & SOS ada kotak **“Butuh bantuan langsung?”**:
- Quitline Berhenti Merokok: **0-800-177-6565** (Senin–Sabtu 08.00–16.00 WIB)
- Quitina: WhatsApp **0821-2590-0597** (jam kantor), Telegram **@Quitina_bot**, chatbot di **p2ptm.kemkes.go.id**

---

## Testing
```bash
python manage.py test
```
Test dasar:
- streak calculation
- quest completion endpoint
- plant stage transitions
