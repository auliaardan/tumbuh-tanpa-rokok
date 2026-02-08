from __future__ import annotations

from django.core.management.base import BaseCommand

from garden.models import Achievement, Quest, QuestType, UnlockableCosmetic, CosmeticType
from learn.models import LearnModule, QuizQuestion


class Command(BaseCommand):
    help = "Seed default quests, achievements, cosmetics, and learn modules."

    def handle(self, *args, **options):
        self.seed_quests()
        self.seed_achievements()
        self.seed_cosmetics()
        self.seed_learn()
        self.stdout.write(self.style.SUCCESS("✅ Seed selesai"))

    def seed_quests(self):
        daily = [
            ("Minum air 2 gelas saat craving", 5),
            ("Jalan cepat 10 menit", 8),
            ("Baca 1 modul (3 menit)", 8),
            ("Napas kotak 1 menit", 5),
            ("Sikat gigi setelah makan", 5),
            ("Tulis 1 pemicu hari ini", 6),
            ("Chat buddy 1 kali", 6),
            ("Rapikan meja 3 menit", 5),
        ]
        weekly = [
            ("Atur quit date", 10),
            ("Pilih buddy", 10),
            ("Buat rencana IF–THEN untuk 1 pemicu", 12),
            ("Buang asbak/korek dari area favorit", 12),
            ("Coba 1 aktivitas pengganti setelah makan", 10),
        ]
        recovery = [
            ("Tulis 2 pemicu yang membuat slip", 10),
            ("Pakai SOS breathing 2x", 10),
            ("Hubungi support (buddy/quitline)", 12),
            ("Buat Plan B yang lebih spesifik", 12),
            ("Ubah 1 hal di lingkungan (hapus pemicu)", 10),
        ]

        for title, pts in daily:
            Quest.objects.get_or_create(title=title, type=QuestType.DAILY, defaults={"points": pts})
        for title, pts in weekly:
            Quest.objects.get_or_create(title=title, type=QuestType.WEEKLY, defaults={"points": pts})
        for title, pts in recovery:
            Quest.objects.get_or_create(title=title, type=QuestType.RECOVERY, defaults={"points": pts})

    def seed_achievements(self):
        achievements = [
            ("milestone_24h", "24 jam", "1 hari bebas rokok. Itu kerja keras."),
            ("milestone_48h", "48 jam", "2 hari bebas rokok. Craving biasanya mulai bergelombang."),
            ("milestone_7d", "7 hari", "Seminggu. Kebiasaan baru mulai terbentuk."),
            ("milestone_14d", "14 hari", "Dua minggu. Kamu sedang membangun identitas baru."),
            ("milestone_30d", "30 hari", "Sebulan. Konsistensi menang."),
            ("milestone_90d", "90 hari", "3 bulan. Waspada situasi berisiko tinggi, tapi kamu kuat."),
            ("milestone_180d", "180 hari", "6 bulan. Banyak orang merasa napas lebih lega."),
            ("milestone_365d", "365 hari", "1 tahun. Ini perjalanan yang luar biasa."),
            ("health_taste_smell", "Rasa & aroma membaik", "Banyak orang melaporkan indera rasa/aroma membaik dalam beberapa hari."),
            ("health_breathing", "Napas lebih nyaman", "Sebagian orang merasakan aktivitas lebih ringan setelah beberapa minggu."),
            ("health_circulation", "Sirkulasi membaik", "Perubahan bertahap; tetap pantau kondisi pribadi."),
            ("health_cough_change", "Perubahan batuk", "Batuk bisa berubah saat paru membersihkan diri."),
            ("money_100k", "Hemat 100 ribu", "Estimasi penghematan mencapai Rp100.000."),
            ("money_250k", "Hemat 250 ribu", "Estimasi penghematan mencapai Rp250.000."),
            ("money_500k", "Hemat 500 ribu", "Estimasi penghematan mencapai Rp500.000."),
            ("money_1jt", "Hemat 1 juta", "Estimasi penghematan mencapai Rp1.000.000."),
        ]
        for code, title, desc in achievements:
            Achievement.objects.get_or_create(code=code, defaults={"title": title, "description": desc})

    def seed_cosmetics(self):
        cosmetics = [
            ("Pot Hijau", 25, CosmeticType.POT, "images/pots/pot_green.svg"),
            ("Pot Biru", 25, CosmeticType.POT, "images/pots/pot_blue.svg"),
            ("Stiker Bintang", 15, CosmeticType.STICKER, "images/stickers/star.svg"),
            ("Stiker Senyum", 15, CosmeticType.STICKER, "images/stickers/smile.svg"),
            ("Skin Pet: Kucing", 60, CosmeticType.PET_SKIN, "images/pets/cat.svg"),
        ]
        for name, cost, ctype, path in cosmetics:
            UnlockableCosmetic.objects.get_or_create(name=name, defaults={"cost_points": cost, "type": ctype, "asset_path": path})

    def seed_learn(self):
        modules = [
            (
                "craving-itu-gelombang",
                "Craving itu gelombang",
                3,
                "<p>Craving biasanya naik, mencapai puncak, lalu turun. Targetmu bukan ‘menghapus’ craving, tapi <strong>melewati gelombang</strong>.</p><ul><li>Gunakan timer 10 menit.</li><li>Alihkan perhatian 2–5 menit.</li><li>Catat pemicu untuk belajar.</li></ul>",
                10,
                [
                    ("Craving biasanya…", ["Naik lalu turun", "Naik terus sampai kamu merokok", "Hanya terjadi malam hari"], 0, "Craving sering berbentuk gelombang."),
                    ("Strategi yang membantu adalah…", ["Timer 10 menit", "Berdebat dengan pikiran", "Menghindari semua aktivitas"], 0, "Menunda & distraksi membantu melewati puncak."),
                ],
            ),
            (
                "strategi-4d",
                "Strategi 4D",
                3,
                "<p>4D: <strong>Delay</strong> (tunda), <strong>Deep breathe</strong> (napas), <strong>Drink water</strong> (minum), <strong>Do something else</strong> (alih aktivitas).</p>",
                10,
                [
                    ("Huruf D pada 4D mencakup…", ["Delay", "Deep breathe", "Drink water"], 0, "Delay adalah langkah pertama: tunda."),
                    ("Salah satu ‘Do something else’ adalah…", ["Jalan 5 menit", "Merokok 1 batang", "Minum alkohol"], 0, "Aktivitas ringan membantu memutus pola."),
                    ("Drink water artinya…", ["Minum air putih", "Minum kopi", "Menyimpan rokok"], 0, "Minum air membantu memberi jeda dan menurunkan sensasi di mulut."),
                    ("Deep breathe artinya…", ["Tarik napas pelan", "Menahan napas tanpa henti", "Merokok untuk tenang"], 0, "Napas pelan membantu menurunkan intensitas craving."),
                ],
            ),
            (
                "pemicu-dan-kebiasaan",
                "Pemicu & kebiasaan (IF–THEN)",
                4,
                "<p>Rencana IF–THEN membuat respons otomatis baru: <em>IF pemicu muncul, THEN lakukan coping</em>.</p><ul><li>IF setelah makan THEN sikat gigi + jalan 3 menit</li><li>IF kopi THEN ganti minum air + permen mint</li></ul>",
                12,
                [
                    ("IF–THEN membantu karena…", ["Membuat rencana spesifik", "Membuat craving hilang total", "Mengandalkan kemauan saja"], 0, "Rencana spesifik mempermudah saat otak ‘autopilot’."),
                    ("Contoh pemicu adalah…", ["Kopi", "Makan sayur", "Menyikat gigi"], 0, "Kopi sering jadi pemicu kebiasaan merokok."),
                    ("Langkah tepat saat pemicu muncul…", ["Ikuti THEN yang sudah disiapkan", "Cari rokok", "Marahi diri sendiri"], 0, "Fokus tindakan, bukan menghakimi."),
                ],
            ),
            (
                "dukungan-sosial",
                "Dukungan sosial itu strategi",
                3,
                "<p>Orang yang punya dukungan cenderung lebih konsisten. Pilih 1 buddy dan 1 layanan dukungan.</p>",
                10,
                [
                    ("Meminta dukungan artinya…", ["Strategi", "Lemah", "Tidak serius"], 0, "Dukungan adalah strategi perilaku."),
                    ("Kalimat singkat yang membantu…", ["Aku lagi berhenti, doain ya", "Aku pasti gagal", "Jangan ganggu"], 0, "Kalimat sederhana menjaga batas."),
                    ("Dukungan bisa berupa…", ["Buddy + layanan dukungan", "Menyalahkan diri", "Menyendiri terus"], 0, "Kombinasi dukungan sosial dan alat bantu meningkatkan konsistensi."),
                ],
            ),
            (
                "mitos-nikotin",
                "Mitos vs fakta nikotin",
                3,
                "<p>Nikotin menyebabkan ketergantungan, tetapi sebagian bahaya rokok berasal dari <strong>pembakaran</strong> dan zat kimia lain dalam asap.</p>",
                10,
                [
                    ("Bahaya utama rokok terutama dari…", ["Zat hasil pembakaran/asap", "Nikotin saja", "Filter"], 0, "Pembakaran menghasilkan banyak zat berbahaya."),
                    ("NRT bertujuan untuk…", ["Mengurangi putus nikotin", "Membuat kamu merokok lebih banyak", "Mengganti rokok selamanya"], 0, "NRT membantu gejala putus agar lebih stabil."),
                ],
            ),
            (
                "stres-dan-emosi",
                "Stres & emosi",
                4,
                "<p>Banyak orang merokok untuk ‘mengatur emosi’. Kita ganti dengan skill: napas, gerak, dan self-compassion.</p>",
                12,
                [
                    ("Saat stres, langkah cepat yang membantu…", ["Napas 1 menit", "Merokok agar tenang", "Menyalahkan diri"], 0, "Napas singkat menurunkan intensitas."),
                    ("Self-compassion berarti…", ["Ramah pada diri saat sulit", "Membiarkan semua", "Tidak peduli"], 0, "Ramah pada diri membantu bangkit."),
                    ("Gerak ringan saat craving membantu karena…", ["Memutus pola kebiasaan", "Membuat craving naik terus", "Tidak ada efek"], 0, "Aktivitas fisik ringan mengalihkan fokus dan menurunkan tegang."),
                ],
            ),
            (
                "slip-recovery",
                "Slip & Recovery Mode",
                3,
                "<p>Slip adalah data. Fokus: identifikasi pemicu, buat rencana next time, dan lakukan Recovery Quest.</p>",
                10,
                [
                    ("Slip sebaiknya dipandang sebagai…", ["Data untuk belajar", "Gagal total", "Alasan berhenti mencoba"], 0, "Pendekatan belajar meningkatkan peluang berhasil."),
                    ("Langkah setelah slip…", ["Catat pemicu", "Sembunyikan kejadian", "Merokok seharian"], 0, "Catatan membantu mencegah pola berulang."),
                ],
            ),
            (
                "edukasi-obat",
                "Edukasi obat (opsional)",
                5,
                "<p>Beberapa opsi yang sering dibahas dengan tenaga kesehatan: <strong>NRT</strong>, <strong>varenicline</strong>, dan <strong>bupropion</strong>. Pilihan tergantung kondisi dan preferensi.</p><p><em>Ini edukasi, bukan resep.</em></p>",
                12,
                [
                    ("Obat/terapi yang sering dipakai untuk berhenti merokok termasuk…", ["NRT, varenicline, bupropion", "Antibiotik", "Vitamin C"], 0, "Tiga opsi utama sering dibahas dengan tenaga kesehatan."),
                    ("Siapa yang perlu konsultasi ekstra dulu?", ["Hamil/menyusui", "Tidak punya pemicu", "Suka musik"], 0, "Kehamilan/menyusui perlu penilaian risiko-manfaat."),
                ],
            ),
        ]

        for slug, title, minutes, body, points, qlist in modules:
            m, _ = LearnModule.objects.get_or_create(
                slug=slug,
                defaults={"title": title, "minutes": minutes, "body_html": body, "points": points},
            )
            m.title = title
            m.minutes = minutes
            m.body_html = body
            m.points = points
            m.is_active = True
            m.save()

            QuizQuestion.objects.filter(module=m).delete()
            for question, options, correct, explanation in qlist:
                QuizQuestion.objects.create(
                    module=m,
                    question=question,
                    options=options,
                    correct_index=correct,
                    explanation=explanation,
                )
