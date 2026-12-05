# Berita Hari Ini dalam Satu Gambar — v4

Entri kompetisi make.fun “Today’s News in One Image: sum up Sunday 6 December 2026” (pot $5, 10 tempat bayar, tenggat 6 Des 2026 22:35 WIB).

## Cara membuat
Jalankan `python3 main.py`. Program menggambar satu PNG 1024x1024 dari nol dengan Pillow (tanpa foto eksternal) dan menyimpannya di `output/todays-news-2026-12-06.png`.

## Yang baru di v4 (dari v3 yang kalah duel 0,20 vs 0,80)
- Peta dunia dengan 13 pin bernomor: pin cocok dengan nomor kartu grid (1 Papua, 2 Siprus Utara, 3 New York, 4 Jenewa, 5 Doha, 6 Yellowstone, 7 Manila, 8 Washington DC, 9 Fort Hood, 10 China, 11 Pakistan, 12 San Antonio, 13 Gambia). Lokasi pertandingan catur (Jenewa) diverifikasi dari Gazeta.uz, Revsportz, dan Khel Now.
- Hierarki hero: 3 hero bernomor (1 Papua, 2 Siprus Utara, 3 Wall Street) + kotak WHY IT MATTERS di kartu lead + strip angka 6 (dulu 4).
- Huruf display serif (DejaVu Serif Bold) untuk headline; adegan lead menggambarkan kerusuhan Wamena (gedung, asap, api, orang berlari), bukan segitiga abstrak.
- Tanggal Waltz diperbaiki: diumumkan Jumat 4 Des (NBC News), bukan 6 Des.

## Yang dipertahankan dari v3
- Disiplin tanggal: semua kartu grid peristiwa 6 Des 2026 atau berlabel latar jelas (Gambia memungut suara 5 Des, Waltz diumumkan 4 Des); serangan Rusia 2 Des dan Lagarde 4 Des tetap di strip EXCLUDED.
- Breadth 23 cerita: 13 kartu (3 hero + 10 grid) + 10 briefs + strip angka 6.
- Legenda STATUS lengkap: semua 13 tag yang dipakai di kartu ada di footer.
- Huruf TrueType tebal terisi, halaman 1024x1024, satu lead jelas, kartu berlatar + banner kategori berkode warna, sumber + tanggal tiap kartu, strip EXCLUDED, fakta terverifikasi.

## Sumber
Semua cerita diverifikasi dari RSS Google News, Minggu 6 Des 2026 (detik, Kompas, AP, Forbes, NDTV, Guardian, Manila Times, NBC News, NYT, CBS, Xinhua, AFP, CNBC, PBS, NPR, Reuters, Gothamist, The Hollywood Reporter, MacRumors, VideoCardz).
