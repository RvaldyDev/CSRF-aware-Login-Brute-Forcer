# CSRF-aware Login Brute Forcer

Script Python untuk menguji ketahanan form login terhadap serangan brute-force pada aplikasi web yang menerapkan proteksi CSRF token.

## Cara Kerja

1. Mengambil halaman login dan mengekstrak nilai `csrf_token` dari HTML menggunakan regex.
2. Membuat session HTTP baru untuk setiap percobaan dan mengirim request `POST` berisi token, username, dan password.
3. Mendeteksi keberhasilan/kegagalan berdasarkan kemunculan pesan error tertentu di response.
4. Menampilkan hasil secara real-time dalam format tabel.

## Fitur

- Penanganan CSRF token otomatis per percobaan, menghindari gagal submit akibat token kadaluarsa.
- Mendukung wordlist username dan password terpisah dari file eksternal.
- Output tabel rapi dengan lebar kolom menyesuaikan data terpanjang.

## Requirements

```bash
pip install requests
```

## Penggunaan

```bash
python3 script.py
```

Sesuaikan parameter di pemanggilan fungsi `brute_force()`:

```python
brute_force(
    url="http://target.local/login.php",
    userlist_path="userlist.txt",
    wordlist_path="passwordlist.txt",
    error="Username atau password salah"
)
```

| Parameter | Keterangan |
| :--- | :--- |
| `url` | URL endpoint form login |
| `userlist_path` | Path ke file daftar username |
| `wordlist_path` | Path ke file daftar password |
| `error` | Teks pesan error yang menandakan login gagal |

## Keterbatasan

- Tidak menangani rate limiting atau CAPTCHA di sisi server.
- Satu request `GET` tambahan per percobaan untuk mengambil token baru, cukup lambat untuk wordlist besar.
- Deteksi hasil bergantung pada kecocokan string error — rentan *false positive/negative* jika pesan error berubah.

## Disclaimer

Tool ini dibuat untuk tujuan edukasi dan pengujian keamanan pada aplikasi/server milik sendiri atau lingkungan lab yang berwenang untuk diuji. Penggunaan terhadap sistem tanpa izin eksplisit adalah ilegal.
