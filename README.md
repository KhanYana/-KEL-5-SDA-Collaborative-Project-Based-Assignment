# Struktur Organisasi Akademik Berbasis Tree

## Tujuan
Simulasi pengelolaan data akademik lima tingkat dengan struktur data Tree:
Universitas (1) → Fakultas (2) → Program Studi (3) → Dosen (4) → Mahasiswa (5).

Program ini dapat menambah, mencari, mengubah, dan menghapus data, menampilkan struktur, menelusuri jalur, serta menghitung dosen atau mahasiswa.

## Persyaratan
- Python 3
- Tanpa library tambahan

## Cara Menjalankan
1. Simpan `organisasi_akademik_tree.py` di satu folder.
2. Buka folder tersebut di Visual Studio Code.
3. Buka Terminal (menu **Terminal → New Terminal**).
4. Jalankan `python organisasi_akademik_tree.py` (macOS/Linux: `python3 organisasi_akademik_tree.py`).
5. Ketik nama universitas, lalu pilih nomor menu.

## Menu
| No. | Menu | Yang diminta program |
|---|---|---|
| 1 | Insert Node | ID induk, ID baru, nama, level, jenjang/semester |
| 2 | Search Node | ID atau nama |
| 3 | Update Node | ID, nama baru, jenjang/semester baru |
| 4 | Delete Node | ID (keturunannya ikut terhapus) |
| 5 | Display Tree | - |
| 6 | Trace Path | ID |
| 7 | Count Members | ID, tingkat (4 = dosen, 5 = mahasiswa) |
| 0 | Exit | - |

Jenjang hanya diminta untuk Program Studi, semester hanya untuk Mahasiswa.

## Contoh Pengisian Data
Nama universitas: `UIN Syarif Hidayatullah Jakarta`. Nama ini sekaligus menjadi ID induk untuk fakultas.

Pilih menu `1` untuk setiap baris, dari atas ke bawah:

| ID induk | ID baru | Nama | Level | Jenjang/Semester |
|---|---|---|---|---|
| UIN Syarif Hidayatullah Jakarta | FST | Fakultas Sains dan Teknologi | 2 | - |
| FST | TIF | Teknik Informatika | 3 | S1 |
| TIF | D001 | Dosen A | 4 | - |
| D001 | M001 | Mahasiswa 1 | 5 | 3 |

Setelah itu coba menu `5`, lalu menu `7` dengan ID `TIF` dan tingkat `5` (hasilnya 1).

## Catatan
- ID harus unik dan peka huruf besar/kecil.
- Data hilang saat program ditutup.
