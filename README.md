# YUSUP Taste

Skill `/yusup-taste`: unggah satu gambar desain (iklan, landing page, atau desain apa pun), skill membaca brief di folder yang sama, lalu mengeluarkan satu prompt final untuk desain akhir yang lebih kuat. Hanya hasil akhir: tanpa Before, tanpa hipotesis, tanpa objek lain di luar desain.

## Cara kerja
1. Taruh gambar dan file brief (mis. `brief.md`, lihat `skill/templates/brief.md`) di folder yang sama.
2. Ketik `/yusup-taste` di Claude dengan gambar itu.
3. Skill mencocokkan brief dengan permintaanmu dan mengambil canvas persis dari brief.
4. Keluarannya: satu baris cek brief + satu code block prompt (positive + negative) untuk Gemini. Kanvas hanya berisi desain final, full-bleed.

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

## Catatan
- Repo ini private; jangan commit aset klien yang sensitif tanpa izin.
- Prompt adalah titik awal. Teks di dalam gambar sering salah eja di model gambar; cek hasilnya terhadap brief.
- Nama model gambar berganti cepat; verifikasi versi terbaru sebelum dipakai.
