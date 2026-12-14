# Rasa Nusantara

**Rasa Nusantara** adalah visualisasi taman rekreasi kuliner bertenaga surya dalam bentuk kawasan 3D low-poly. Aplikasi dibuat dengan Python, NumPy, dan Matplotlib. Pengguna dapat melihat kawasan, mengganti suasana siang dan malam, mengatur kamera, serta mengontrol animasi air.

## Tampilan

| Mode siang | Mode malam |
| --- | --- |
| ![Tampilan Rasa Nusantara pada mode siang](outputs/refined-day.png) | ![Tampilan Rasa Nusantara pada mode malam](outputs/refined-night.png) |

## Fitur

- Kawasan 3D berisi Solar Cafe dengan panel surya, Tirta Pool, Karaoke Pavilion, Outdoor Cinema, Pasar Rasa Nusantara, taman, dan pagar.
- **Day/Night Mode** dengan pencahayaan malam, bohlam dekoratif, dan empat lampu utama yang terhubung ke visualisasi PLTS.
- **Animasi air** dengan riak bergerak; animasi mulai otomatis dan dapat dijeda atau dilanjutkan.
- **Kontrol kamera** untuk orbit, zoom, proyeksi orthographic/perspective, dan reset tampilan.
- **Energy paths** untuk menampilkan atau menyembunyikan jalur visual dari panel surya ke sistem energi dan lampu.
- Label kawasan yang dapat ditampilkan atau disembunyikan.
- Jendela aplikasi terbuka dalam mode windowed dengan kawasan dan kontrol yang disesuaikan dengan ukuran layar. Fullscreen tetap tersedia melalui F11.

## Persyaratan

- Python 3.9 atau lebih baru.
- Backend GUI Matplotlib yang mendukung jendela interaktif. TkAgg dapat digunakan pada instalasi Python yang menyertakan Tk.
- Dependensi Python di [requirements.txt](requirements.txt): NumPy dan Matplotlib.

## Instalasi dan menjalankan aplikasi

Jalankan perintah berikut dari folder proyek.

```bash
python -m venv .venv
```

Aktifkan virtual environment:

```powershell
# Windows PowerShell
.venv\Scripts\Activate.ps1
```

```bash
# Linux atau macOS
source .venv/bin/activate
```

Pasang dependensi dan jalankan aplikasi:

```bash
python -m pip install -r requirements.txt
python main.py
```

## Kontrol

| Input | Fungsi |
| --- | --- |
| Seret mouse | Memutar sudut pandang kawasan |
| Scroll ke atas/bawah | Zoom kamera |
| `N` atau tombol **Night Mode** | Beralih antara Day Mode dan Night Mode |
| `Space` atau tombol **Pause Water** | Jeda atau lanjutkan riak air |
| `O` / `P` atau tombol proyeksi | Ganti proyeksi orthographic / perspective |
| `E` atau tombol **Show Energy** | Tampilkan atau sembunyikan jalur energi |
| `L` atau tombol **Hide Labels** | Tampilkan atau sembunyikan label kawasan |
| `T` atau tombol **Transform** | Aktifkan atau batalkan transformasi demonstrasi |
| `R` atau tombol **Reset Camera** | Kembalikan kamera ke tampilan awal seluruh kawasan |
| `F11` | Toggle fullscreen |
| `Esc` | Keluar dari fullscreen |

## Struktur proyek

```text
.
|-- main.py                 # Inisialisasi aplikasi, antarmuka, dan kontrol
|-- config.py               # Konfigurasi warna, posisi, dan kamera
|-- requirements.txt        # Dependensi Python
|-- core/
|   |-- primitives.py       # Pembuat geometri dasar
|   |-- scene.py            # Mesh, node, dan penggambaran scene
|   `-- transformations.py  # Matriks transformasi 3D
|-- objects/                # Model lingkungan dan objek kawasan
|-- systems/
|   |-- animation.py        # Animasi riak air
|   |-- camera.py           # Kamera, orbit, zoom, dan proyeksi
|   `-- solar.py            # Simulasi visual energi dan pencahayaan
`-- outputs/                # Gambar referensi mode siang dan malam
```

## Catatan

Ini adalah visualisasi 3D berbasis Matplotlib; jalur energi dan PLTS ditampilkan sebagai elemen visual di dalam scene.
