# Panduan memasang dan mengustomisasi profil

Repo ini adalah README profil GitHub **Rendi Asyari (`renn-ary`)**. Banner, rail teknologi, badge kontak, dan footer dibuat sebagai SVG lokal. Tidak perlu Node.js atau layanan gambar pihak ketiga.

## Repo profil

Nama repo profil GitHub harus sama dengan username:

```text
renn-ary/renn-ary
```

README ini menggunakan GitHub Actions untuk memperbarui statistik dan grafik kontribusi. Upload isi repo ke root repo profil agar workflow dapat berjalan.

## Kustomisasi cepat

1. **Foto:** ganti `assets/src/avatar.png`, lalu jalankan `python tools/build_assets.py`. Foto akan dipotong otomatis untuk banner desktop dan mobile.
2. **Warna:** ubah `BG`, `INK`, `BLUE`, `MINT`, `VIOLET`, dan konstanta palet lain di bagian atas `tools/build_assets.py`, lalu jalankan generator yang sama.
3. **Isi profil:** edit teks dan tabel di `README.md`. Data yang belum ada disediakan sebagai kolom template kosong.
4. **Banner dan SVG:** identitas, motto, teknologi, badge sosial, serta kartu portofolio berada di `tools/build_assets.py`. Jalankan `python tools/build_assets.py` setelah mengubahnya.
5. **Statistik:** jalankan `python tools/build_stats.py` saat online. Workflow `Refresh GitHub signal` juga memperbaruinya setiap hari.
6. **Preview:** buka `preview.html` di browser tanpa perlu push.

## File yang biasa dikustomisasi

| File | Kegunaan |
| --- | --- |
| `README.md` | Profil, pendidikan, pengalaman, portofolio, pencapaian, dan kontak |
| `assets/src/avatar.png` | Foto untuk banner |
| `tools/build_assets.py` | Palet, teks SVG, stack, kartu portofolio, dan badge sosial |
| `tools/build_stats.py` | Username GitHub untuk data statistik |
| `assets/hero.svg`, `assets/hero-mobile.svg` | Banner yang dihasilkan otomatis |
| `assets/stack.svg`, `assets/featured-project.svg`, `assets/social/*.svg` | Rail teknologi, template proyek, dan badge yang dihasilkan otomatis |
| `preview.html` | Preview aset lokal |

Jangan edit SVG hasil generator secara manual; perubahan akan tertimpa saat generator dijalankan. Statistik membaca data publik dari akun yang ditentukan oleh `USER` di `tools/build_stats.py`.

## Menjalankan secara lokal

```powershell
python tools/build_assets.py
python tools/build_stats.py
```

Untuk melihat hasil, buka `preview.html`. Statistik memerlukan koneksi internet; generator aset tidak memerlukan dependensi Python tambahan.

Setelah push ke `renn-ary/renn-ary`, workflow statistik berjalan otomatis. Workflow kontribusi memakai pemilik repo sebagai username, jadi tetap mengikuti akun `renn-ary`.
