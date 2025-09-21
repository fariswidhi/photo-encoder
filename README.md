# Face Encoder

Aplikasi Python web service untuk menghasilkan encoding wajah menggunakan library `face_recognition`. Interface web yang memungkinkan upload foto dan mendapat response encoding secara real-time.

## Fitur

- ✅ Mendukung format gambar: JPEG, PNG, BMP, TIFF
- ✅ Menghasilkan encoding wajah berupa array 128 angka float
- ✅ Output dalam format JSON yang mudah dibaca
- ✅ Error handling untuk kasus tidak ada wajah terdeteksi
- ✅ Validasi file dan format gambar

## Instalasi

### 1. Persyaratan Sistem

Pastikan Anda memiliki Python 3.7+ terinstall di sistem Anda.

### 2. Install Dependencies

```bash
# Clone atau download project ini
cd photo-encoder

# Install dependencies
pip install -r requirements.txt
```

**Catatan untuk macOS:**
Jika mengalami masalah saat install dlib, coba install cmake terlebih dahulu:
```bash
brew install cmake
pip install dlib
```

**Catatan untuk Windows:**
Anda mungkin perlu install Visual Studio Build Tools untuk kompilasi dlib.

## Cara Penggunaan

#### Menjalankan Web Service

```bash
# Jalankan server Flask
python app.py
```

Server akan berjalan di `http://localhost:8080`

#### Menggunakan Web Interface

1. Buka browser dan akses `http://localhost:8080`
2. Drag & drop foto atau klik "Pilih Foto"
3. Upload foto (JPEG, PNG, BMP, TIFF)
4. Dapatkan hasil encoding dalam format JSON
5. Copy encoding atau download hasil sebagai file JSON

#### API Endpoint

Anda juga bisa menggunakan API endpoint secara langsung:

```bash
# POST request ke /api/encode
curl -X POST -F "file=@foto_wajah.jpg" http://localhost:8080/api/encode
```

**Response API:**
```json
{
  "success": true,
  "face_encoding": [array 128 angka float],
  "encoding_length": 128,
  "faces_detected": 1,
  "filename": "foto_wajah.jpg",
  "file_size": 245760,
  "message": "Berhasil! Encoding wajah berisi 128 angka float."
}
```

### Contoh Response Error

```json
{
  "success": false,
  "error": "Tidak ada wajah yang terdeteksi dalam gambar",
  "suggestions": [
    "Pastikan gambar mengandung wajah yang jelas",
    "Wajah tidak terlalu kecil atau buram", 
    "Pencahayaan cukup baik"
  ]
}
```

## Struktur Response JSON

| Field | Tipe | Deskripsi |
|-------|------|-----------|
| `success` | boolean | Status keberhasilan pemrosesan |
| `face_encoding` | array | Array berisi 128 angka float encoding wajah |
| `encoding_length` | integer | Jumlah elemen dalam array (selalu 128) |
| `faces_detected` | integer | Jumlah wajah yang terdeteksi |
| `filename` | string | Nama file yang diupload |
| `file_size` | integer | Ukuran file dalam bytes |
| `message` | string | Pesan sukses atau error |

## Tips Penggunaan

1. **Kualitas Gambar**: Gunakan gambar dengan resolusi yang cukup dan pencahayaan yang baik
2. **Ukuran Wajah**: Pastikan wajah tidak terlalu kecil dalam gambar (minimal 50x50 pixel)
3. **Satu Wajah**: Jika ada multiple wajah, aplikasi akan memproses wajah pertama yang terdeteksi
4. **Format File**: Gunakan format JPEG atau PNG untuk hasil terbaik

## Troubleshooting

### Error saat instalasi dlib
```bash
# Untuk macOS
brew install cmake
export CMAKE_BUILD_PARALLEL_LEVEL=4
pip install dlib

# Untuk Ubuntu/Debian
sudo apt-get install cmake
sudo apt-get install libopenblas-dev liblapack-dev
pip install dlib
```

### Memory Error
Jika mengalami memory error pada gambar besar, coba resize gambar terlebih dahulu atau gunakan gambar dengan resolusi lebih kecil.

## Dependencies

- `face_recognition==1.3.0` - Library utama untuk face recognition
- `dlib==19.24.2` - Library machine learning untuk computer vision
- `numpy==1.24.3` - Library untuk operasi array numerik
- `Pillow==10.0.0` - Library untuk manipulasi gambar
- `click==8.1.7` - Library untuk command line interface
- `Flask==2.3.3` - Web framework untuk web service
- `Werkzeug==2.3.7` - WSGI utility library untuk Flask

## Lisensi

Project ini dibuat untuk tujuan edukasi dan pengembangan.

## Kontribusi

Silakan buat issue atau pull request jika ingin berkontribusi pada project ini.