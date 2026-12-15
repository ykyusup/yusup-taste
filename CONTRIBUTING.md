# Mencatat desain ke log

Desain boleh berstatus `dipakai` atau lebih tinggi jika:
1. Canvas persis sesuai brief.
2. Semua teks wajib dari brief ada dan ejaannya benar di hasil akhir.
3. Minimal 3 dari 5 tuas berubah dari desain asli (`fokus`, `headline`, `layout`, `bukti`, `warna`).
4. Kanvas hanya berisi desain final, tanpa bingkai, anotasi, atau mockup.

## Langkah
1. Buat `library/<brand-proyek>/` berisi brief, gambar asli, prompt final, dan hasil.
2. Tambah satu baris ke `data/yusup_log.csv`. Pisahkan tuas dengan `|`, mis. `fokus|headline|layout`.
3. Jalankan `make validate && make test && make readme`.
4. Hasil ditolak? Simpan di `archive/rejected/` dengan alasannya.
5. Setelah iklan berjalan, isi `ctr`, ubah status ke `menang` atau `kalah`, dan catat pelajaran.
