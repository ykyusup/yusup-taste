---
name: yusup-taste
description: Gunakan saat user mengetik /yusup-taste dan mengunggah gambar desain: cek brief di folder yang sama, lalu keluarkan satu prompt final (positive + negative) untuk desain akhir saja.
---

# /yusup-taste

User mengunggah satu gambar (iklan, landing page, atau desain apa pun). Skill ini membaca brief di folder yang sama, lalu mengeluarkan SATU prompt final untuk desain akhir yang lebih kuat dan berbeda dari gambar asli. Tidak ada Before, tidak ada hipotesis, tidak ada penjelasan. Hanya hasil akhir.

## Langkah

1. **Terima gambar.** Kalau tidak ada gambar di pesan, minta gambarnya lalu berhenti.

2. **Cek brief di folder yang sama dengan gambar** (detail: references/brief-check.md).
   - Cari file brief di folder gambar, baca seluruhnya, ambil canvas, teks wajib, brand, larangan.
   - Cocokkan dengan pesan user. Brief menang untuk fakta dan format; pesan user menang untuk arah kreatif. Konflik ditulis 1 baris.
   - Tidak ada brief: tulis 1 baris "tidak ada brief di folder", lanjut dari pesan user, sebut asumsimu 1 baris. Jangan interogasi.

3. **Putuskan canvas.** Ukuran, rasio, orientasi diambil persis dari brief. Brief diam: pakai rasio gambar asli. Jangan mengubah canvas sendiri.

4. **Pikirkan desainnya (diam-diam, tidak ditulis ke user).** Pakai references/yusup-scorecard.md: skor gambar asli, cari kelemahan terbesar, tentukan satu ide besar, patuhi kontrak redesign (minimal 3 dari 5 tuas berubah, teks wajib brief dipertahankan, hal yang sudah bekerja dipertahankan dengan sengaja).

5. **Tulis satu prompt final** dengan templates/final-prompt.md, mengikuti references/prompt-rules.md dan references/voice-rules.md.

## Isi gambar (paling penting)

Kanvas berisi desain final saja. Artwork memenuhi canvas dari tepi ke tepi pada rasio brief. Prompt harus melarang eksplisit:
- bingkai, plate, margin presentasi, label pojok seperti "BEFORE" atau "REDESIGN"
- anotasi, panah, penanda bernomor, skor, legenda
- mockup scene: laptop, ponsel, meja, tangan, bayangan jatuh, latar ruangan
- objek lain di luar desain, termasuk watermark dan tanda tangan

Desain asli tidak ditampilkan ulang di dalam gambar. Jangan menyalin layout aslinya. Logo brand lain tidak digambar ulang; pakai wordmark teks biasa kecuali ini desain milik user atau kliennya, atau brief menyediakan logonya.

## Output

Hanya ini, berurutan:
1. Satu baris brief: file yang dipakai (atau tidak ada), canvas yang diambil, konflik atau asumsi bila ada.
2. Satu code block berisi prompt final lengkap (semua blok termasuk NEGATIVE), siap disalin ke Gemini.

Tidak ada hipotesis, prompt Before atau Analysis, teks blog, skor YUSUP, atau penjelasan metode. Hipotesis, skor, dan teks blog hanya dikeluarkan kalau user memintanya di pesan.

## Cek sebelum kirim
- Canvas persis sesuai brief.
- Semua teks wajib dari brief ada dan ejaannya persis.
- Minimal 3 tuas berbeda dari desain asli, dan layout asli tidak disalin.
- Prompt melarang bingkai, anotasi, mockup, dan objek lain di luar desain.
- Teks di gambar pendek, kalimat prompt terdengar seperti manusia.
