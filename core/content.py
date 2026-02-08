from __future__ import annotations
from dataclasses import dataclass
from datetime import date

# -----------------------------
# Konten mikro (copy-ready)
# Semua teks: Bahasa Indonesia, nada profesional namun hangat.
# -----------------------------

DAILY_TIPS_45: list[str] = [
    'Tarik napas pelan 3 kali sebelum memutuskan apa pun. Jeda kecil sering jadi pembeda besar.',
    'Simpan botol air di dekatmu. Saat craving, minum 2–3 teguk dulu, baru pilih langkah berikutnya.',
    'Ganti ritual: setelah makan, langsung sikat gigi atau kunyah permen karet tanpa gula.',
    'Kalau biasanya merokok sambil kopi/teh, coba ganti cangkir pertama dengan air hangat atau infused water.',
    'Craving itu seperti gelombang: naik, puncak, lalu turun. Tugasmu hanya ‘berselancar’ 3–5 menit.',
    'Siapkan ‘zona bebas rokok’ di rumah: buang asbak, korek, dan barang pemicu dari area favoritmu.',
    'Ubah rute: kalau warung/spot tertentu memicu, pilih jalan lain selama 1–2 minggu pertama.',
    'Pakailah aturan 10 menit: tunda 10 menit, lakukan distraksi, lalu putuskan lagi.',
    'Tulis 1 alasan berhenti hari ini (sekecil apa pun). Mengingat alasan = menguatkan otot keputusan.',
    'Kalau tangan ‘gatal’, pegang sesuatu: stres ball, pulpen, kunci, atau gelang karet.',
    'Setiap craving yang kamu lewati adalah latihan kemenangan—bukan soal kuat, tapi soal strategi.',
    'Jadwalkan camilan sehat kecil (buah/kacang) agar mulut punya ‘tugas’ tanpa rokok.',
    'Kurangi pemicu lapar: makan teratur membantu mood dan mengurangi keinginan impulsif.',
    'Pastikan tidur cukup. Kurang tidur bikin emosi lebih mudah terpancing dan craving terasa lebih berat.',
    'Jika kamu biasa merokok saat jeda kerja, ganti dengan jalan 3 menit atau peregangan leher-bahu.',
    '‘Teman merokok’ bukan musuh. Latih kalimat singkat: “Aku lagi berhenti, doain ya.”',
    'Atur ulang dompet: simpan uang rokok ke amplop ‘Hadiah Diri’—lihat progresnya tumbuh.',
    'Rasa cemas saat berhenti itu umum. Coba napas kotak 4-4-4-4 selama 1 menit.',
    'Batasi alkohol dulu—banyak orang tergelincir saat minum karena kontrol menurun.',
    'Siapkan daftar ‘3 hal cepat’: minum air, cuci muka, keluar ruangan 2 menit.',
    'Kalau kamu slip, itu data—bukan gagal. Catat pemicu, pilih 1 hal yang ingin dicoba lain kali.',
    'Jangan biarkan “sudah terlanjur” jadi alasan lanjut. Reset hari ini, bukan minggu depan.',
    'Rokok pertama hari ini adalah yang paling penting untuk ditolak. Fokus pada 1 keputusan saja.',
    'Rayakan hal kecil: 1 jam, 1 sore, 1 rapat tanpa rokok = tetap layak dirayakan.',
    'Taruh pengingat visual: foto keluarga/anak/tujuan di layar kunci HP atau dompet.',
    'Kalau ngidam setelah makan, coba “dessert sehat”: buah + air, lalu jalan 2 menit.',
    'Gunakan tangan: cuci piring, rapikan meja, atau lipat baju saat craving datang.',
    'Latih ‘kalimat penyelamat’: “Craving akan lewat. Aku tidak harus menuruti.”',
    'Kalau kamu merokok karena stres, coba ‘stres-brief’: tulis 3 kata tentang stresmu, lalu tarik napas.',
    'Minum kopi? Turunkan kafein sementara. Kafein bisa bikin jantung berdebar dan memicu craving.',
    'Ubah tempat duduk: posisi tertentu di teras/kantor sering jadi pemicu kebiasaan.',
    'Jangan berdebat dengan craving. Alihkan perhatian dengan aktivitas kecil 2–5 menit.',
    'Cek tubuh: lapar? haus? lelah? emosi? Kadang craving adalah sinyal kebutuhan lain.',
    'Buat ‘kotak alat’: permen mint, tusuk gigi, tisu basah, minyak kayu putih, catatan motivasi.',
    'Kalau sulit pagi hari, fokus pada rutinitas baru: mandi, sarapan, berangkat tanpa rokok.',
    'Jangan sendirian saat berat: chat buddy, keluarga, atau layanan dukungan yang tersedia.',
    'Jika kamu menggunakan NRT, ikuti cara pakai yang benar—dosis tepat sering mengurangi craving.',
    'Batasi paparan asap rokok orang lain. Selain memicu, itu juga bisa membuatmu ‘kangen’.',
    'Saat berkumpul, pegang minuman non-alkohol di tangan untuk mengurangi dorongan ‘ikut merokok’.',
    'Gunakan musik: 1 lagu favorit = timer craving. Targetmu hanya lewat sampai lagu selesai.',
    'Setelah 3 hari, banyak gejala putus nikotin mulai mereda. Ingat: puncak bukan selamanya.',
    'Kalau kamu batuk setelah berhenti, itu bisa tanda paru mulai membersihkan diri. Pantau dan tetap aman.',
    'Tidak ada “cara sempurna”. Ada cara yang kamu ulang sampai jadi kebiasaan baru.',
    'Di akhir hari, tanyakan: “Apa 1 hal yang membuatku berhasil hari ini?” lalu simpan jawabannya.',
    'Besok tidak harus lebih mudah—cukup sedikit lebih siap: siapkan rencana pemicu paling sering malam ini.',
]


@dataclass(frozen=True)
class CopingCard:
    title: str
    body: str


COPING_CARDS_25: list[CopingCard] = [
    CopingCard('Napas Kotak 1 Menit', 'Tarik 4 hitungan → tahan 4 → hembus 4 → tahan 4. Ulangi 4 siklus.'),
    CopingCard('Minum Air + Jeda', 'Minum 2 gelas kecil air. Rasakan dingin/hangatnya, lalu tunda 10 menit.'),
    CopingCard('Jalan Cepat 5 Menit', 'Keluar ruangan atau keliling rumah/kantor. Gerak tubuh memutus pola kebiasaan.'),
    CopingCard('Urge Surfing', 'Amati sensasi craving (di mulut/dada/pikiran) tanpa melawan. Nilai 0–10, tunggu turun.'),
    CopingCard('Ganti Mulut', 'Permen mint/permen karet tanpa gula/iris wortel. Beri mulut ‘pekerjaan’ aman.'),
    CopingCard('Tangan Sibuk', 'Pegang stres ball, pulpen, atau lipat kertas. Tangan sibuk = kebiasaan lama melemah.'),
    CopingCard('Mandi Cepat / Cuci Muka', 'Air membantu reset sistem saraf. Bonus: aroma sabun jadi ‘ritual baru’.'),
    CopingCard('Musik Satu Lagu', 'Putar 1 lagu. Target: bertahan sampai lagu selesai tanpa merokok.'),
    CopingCard('Chat 1 Orang', 'Kirim pesan singkat: “Aku lagi craving, temenin 2 menit ya.”'),
    CopingCard('3-2-1 Grounding', 'Sebut 3 yang kamu lihat, 2 yang kamu dengar, 1 yang kamu rasakan. Bawa fokus ke saat ini.'),
    CopingCard('Tuliskan Pemicu', 'Tulis: Pemicu → Pikiran → Respon baru. Contoh: kopi → ‘pengen’ → minum air + jalan.'),
    CopingCard('Ganti Rute', 'Jika pemicu adalah lokasi tertentu, ubah rute 1–2 minggu. Hindari ‘autopilot’.'),
    CopingCard('Sikat Gigi', 'Rasa segar mulut sering menurunkan dorongan merokok setelah makan.'),
    CopingCard('Teh Hangat', 'Pegang cangkir hangat dan minum pelan. Sensasi hangat menenangkan dan mengganti ritual.'),
    CopingCard('Peregangan 60 Detik', 'Putar bahu, rentangkan leher, buka dada. Tubuh rileks, pikiran ikut turun.'),
    CopingCard('Beres-beres Mini', 'Rapikan meja 2 menit. Aktivitas sederhana mengalihkan otak dari craving.'),
    CopingCard('Tunda 10 Menit', 'Set timer 10 menit. Kalau masih ingin, tunda 10 menit lagi. Biasanya gelombang turun.'),
    CopingCard('Snack Protein Kecil', 'Kacang/tempe/telur rebus (secukupnya). Menstabilkan lapar yang sering mirip craving.'),
    CopingCard('Aroma Penolong', 'Aromaterapi ringan (mis. minyak kayu putih) atau wangi favorit. Tarik napas 3 kali.'),
    CopingCard('Kalimat Penguat', 'Ucapkan: “Craving itu sementara. Aku memilih sehat.” Ulang 3 kali.'),
    CopingCard('Rencana IF–THEN', 'IF craving setelah makan THEN sikat gigi + jalan 3 menit. Tempel di tempat terlihat.'),
    CopingCard('Buat ‘Zona Aman’', 'Pindah ke tempat bebas rokok. Ganti konteks, ganti kebiasaan.'),
    CopingCard('Main Bubble Pop 20 Detik', 'Fokus memecah gelembung 20 detik. Distraksi cepat memutus loop impuls.'),
    CopingCard('Hubungi Dukungan', 'Telepon/WA layanan dukungan atau buddy. Meminta bantuan adalah skill, bukan lemah.'),
    CopingCard('Self-Compassion 30 Detik', 'Letakkan tangan di dada, tarik napas. Katakan: “Ini sulit, tapi aku tidak sendirian.”'),
]

RECOVERY_MESSAGES_10: list[str] = [
    'Slip bukan akhir cerita—ini catatan lapangan. Yuk ambil 1 pelajaran kecil dan lanjutkan.',
    'Kamu sudah berani jujur mencatat. Itu langkah dewasa yang mempercepat pulih.',
    'Satu rokok tidak menghapus semua usaha. Hari ini kita fokus pada langkah berikutnya.',
    'Ayo evaluasi tanpa menghakimi: pemicu apa yang paling kuat barusan?',
    'Kamu tidak ‘kembali ke nol’. Kamu membawa pengalaman dan strategi baru.',
    'Tanamanmu sedang layu sebentar—bukan mati. Satu Recovery Quest saja bisa bantu pulih.',
    'Tarik napas. Rasa kecewa boleh ada, tapi jangan biarkan itu memegang setir.',
    'Kalau ada situasi yang sama besok, rencana kecil apa yang mau kamu coba?',
    'Kemenangan bukan berarti tidak pernah tergelincir, tapi kembali bangkit lebih cepat.',
    'Terima kasih sudah tetap muncul di aplikasi ini. Konsistensi hadir = peluang berhasil makin besar.',
]

def tip_of_the_day(d: date | None = None) -> str:
    """Ambil 1 tip harian secara deterministik (berdasarkan tanggal)."""
    if d is None:
        d = date.today()
    idx = d.toordinal() % len(DAILY_TIPS_45)
    return DAILY_TIPS_45[idx]
