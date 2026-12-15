# Brief Check

Brief selalu dicari di folder yang sama dengan gambar yang diunggah.

## Cara mencari
1. Lihat isi folder gambar.
2. Kandidat: nama berisi "brief" (huruf besar/kecil tidak penting), atau file .md, .txt, .pdf, .docx di folder itu.
3. Lebih dari satu kandidat: pakai yang namanya paling dekat dengan "brief", lalu sebut file mana yang dipakai.
4. Baca seluruh isinya, jangan hanya judul.

## Yang diambil
- Tujuan dan platform
- Audiens
- Canvas: ukuran, rasio, orientasi, safe area
- Teks wajib persis: headline, harga, CTA, nama, alamat, tanggal, syarat
- Brand: warna (hex), font, logo yang tersedia
- Larangan: kata, visual, orang, klaim
- Referensi gaya

## Aturan konflik
| Situasi | Yang menang |
|---|---|
| Brief vs pesan user soal fakta dan format (canvas, teks wajib, brand, larangan) | Brief |
| Brief vs pesan user soal arah kreatif (mood, ide, gaya) | Pesan user |
| Brief tidak menyebut canvas | Rasio gambar asli |
| Brief tidak ada | Pesan user + isi gambar, asumsi ditulis 1 baris |

Konflik ditulis dalam 1 baris di output, tanpa penjelasan panjang.

## Contoh baris output
`Brief: brief-promo-desember.md · canvas 1080×1350 (4:5) · konflik: pesanmu minta headline "Diskon 50%", brief menulis "Hemat 50%"; aku ikut brief.`
