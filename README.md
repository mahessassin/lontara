# Alih Aksara Lontara

Kode sumber situs **[aksara.terus.in/lontara](https://aksara.terus.in/lontara/)**: alat gratis untuk menulis aksara Lontara, aksara Bugis dan Makassar dari Sulawesi Selatan.

- **Alih aksara**: ubah tulisan Latin ke aksara Lontara dan sebaliknya, dengan pilihan ragam Bugis (bawaan) atau Makassar. Tanda vokal i, u, é, o, dan e pepet dipasang otomatis. Konsonan di akhir suku kata tidak ditulis, seperti dalam naskah lontara. Pada ragam Bugis, ngk, mp, nr, dan nc di depan vokal memakai huruf ngka, mpa, nra, dan nca. Titik dan koma menjadi pallawa. Angka tetap 0–9 karena aksara Lontara tidak punya angka.
- **Gambar**: jadikan tulisan aksara gambar untuk media sosial.
- **Dokumen**: tulis dokumen beraksara Lontara, sisipkan gambar, lalu cetak atau simpan PDF. Ragamnya bisa dipilih per dokumen.
- **Pappaseng**: pesan leluhur Bugis dan Makassar, masing-masing dalam ragam bahasanya.
- **Tabel huruf**: huruf dasar, huruf sengau, tanda vokal, dan tanda baca.

Aksara ditampilkan dengan font Noto Sans Buginese.

## Cara kerja

Situs ini hanya berisi HTML, CSS, dan JavaScript biasa. Mesin alih aksara ada di `transliterasi.js` (`AksaraLontara.aturRagam('makassar')` untuk mengganti ragam, atau opsi `{ ragam }` per panggilan). `index.html` dibangun oleh `_alat/buat-lontara.py` dari halaman [Alih Aksara Jawa](https://github.com/mahessassin/jawa), dan `dokumen/index.html` oleh `_alat/buat-dokumen.py` dari halaman Dokumen [Alih Aksara Kawi](https://github.com/mahessassin/kawi); ubah skrip itu, jangan berkas HTML-nya langsung. Semua pengolahan teks terjadi di browser pengguna.

## Lisensi

- **Kode program**: MIT
- **Materi dan tulisan**: CC BY-NC-SA 4.0
- **Font**: SIL Open Font License 1.1

Rinciannya ada di [LICENSE](LICENSE).

Dibuat oleh **Mahesa Muhammad Elba**.
