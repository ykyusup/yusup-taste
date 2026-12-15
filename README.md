# YUSUP Taste

Skill `/yusup-taste`: unggah satu gambar desain (iklan, landing page, atau desain apa pun), skill membaca brief di folder yang sama, lalu mengeluarkan satu prompt final untuk desain akhir yang lebih kuat. Hanya hasil akhir: tanpa Before, tanpa hipotesis, tanpa objek lain di luar desain.

## Cara kerja
1. Taruh gambar dan file brief (mis. `brief.md`, lihat `skill/templates/brief.md`) di folder yang sama.
2. Ketik `/yusup-taste` di Claude dengan gambar itu.
3. Skill mencocokkan brief dengan permintaanmu dan mengambil canvas persis dari brief.
4. Keluarannya: satu baris cek brief + satu code block prompt (positive + negative) untuk Gemini. Kanvas hanya berisi desain final, full-bleed.

## Contoh pemakaian
Folder proyek:
```
library/promo-desember/
  brief.md          # dari skill/templates/brief.md
  desain-lama.png   # gambar yang diunggah
```
Pesan ke Claude: `/yusup-taste` + `desain-lama.png`, plus arah kreatif kalau ada ("lebih tenang, fokus ke harga").

Yang kembali:
1. Satu baris cek brief, mis. `Brief: brief.md · canvas 1080×1350 (4:5) · konflik: tidak ada`.
2. Satu code block prompt final (CONTEXT sampai NEGATIVE). Tempel ke Gemini Nano Banana.

## Prinsip
- **Hanya hasil akhir.** Tidak ada Before, hipotesis, skor, atau teks blog kecuali diminta.
- **Brief menang untuk fakta.** Canvas, teks wajib, brand, dan larangan diambil dari brief. Arah kreatif dari pesanmu.
- **Berbeda, bukan dipoles.** Minimal 3 dari 5 tuas berubah: fokus, headline, layout, bukti, warna.
- **Hanya desain di kanvas.** Full-bleed, tanpa bingkai, label, anotasi, mockup, atau objek lain.
- **Suara manusia.** Kalimat prompt dan copy di desain terdengar seperti orang bicara, bukan bahasa AI.

## Dasar framework
YUSUP adalah penamaan ulang skor CLEAR milikku: Yearning, Unity, Standout, Usability, Proof. Aturan menulis prompt mengikuti CLEAR Lo (Concise, Logical, Explicit, Adaptive, Reflective). Alur analisis memakai CLEAR Baxter (Context, Learn, Evaluate, Act, Refine) dan sikap membaca memakai CLEAR umpan balik (Calm, Listen, Evaluate, Act, Repair). Detail: `skill/references/`.

## Instal
Salin seluruh folder `skill/` (termasuk `references/` dan `templates/`) dan beri nama `yusup-taste`.

**Claude Code (komputer mana pun)**
```
git clone https://github.com/ykyusup/yusup-taste
mkdir -p ~/.claude/skills
cp -r yusup-taste/skill ~/.claude/skills/yusup-taste
```
Per proyek: ganti tujuan jadi `<proyek>/.claude/skills/yusup-taste`.

**Claude.ai / aplikasi Claude**
```
make package    # menghasilkan dist/yusup-taste.skill
```
Unggah file itu lewat Settings > Capabilities > Skills (tersedia jika organisasimu mengizinkan).

Perbarui: `git pull`, lalu salin ulang folder `skill/`.

## Struktur
```
skill/        SKILL.md + references/ (cek brief, skor YUSUP, aturan prompt, suara manusia) + templates/
data/         yusup_log.csv, catatan desain yang sudah dibuat
library/      satu folder per proyek: brief, gambar asli, prompt final, hasil
archive/      hasil ditolak + alasan (pelajaran)
scripts/      validate_library.py
tests/        tes validasi
config.yaml   tuas redesign, status, platform, tool
generate_readme.py   membangun tabel di bawah dari CSV
```

## Pakai
```
make install
make validate   # validasi CSV terhadap config.yaml
make test
make readme     # perbarui tabel di bawah
make package    # bangun dist/yusup-taste.skill
```

## Log desain
<!-- LIBRARY:START -->
_Belum ada desain. Catat di `data/yusup_log.csv` setelah `/yusup-taste` dipakai._
<!-- LIBRARY:END -->

## Masalah umum
- **Skill tidak muncul:** pastikan foldernya bernama `yusup-taste` dan berisi `SKILL.md` di dalamnya, lalu mulai sesi baru.
- **Rujukan ke references hilang:** kamu menyalin `SKILL.md` saja. Salin seluruh folder `skill/`.
- **Brief tidak terbaca:** taruh di folder yang sama dengan gambar, dengan nama berisi `brief`.
- **Teks salah eja di hasil Gemini:** pendekkan teks di prompt (headline maksimal 12 kata, label maksimal 4 kata) lalu generate ulang.

## Catatan
- Repo ini private; jangan commit aset klien yang sensitif tanpa izin.
- Prompt adalah titik awal. Teks di dalam gambar sering salah eja di model gambar; cek hasilnya terhadap brief.
- Nama model gambar berganti cepat; verifikasi versi terbaru sebelum dipakai.
