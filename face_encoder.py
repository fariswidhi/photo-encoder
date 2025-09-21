#!/usr/bin/env python3
"""
Face Encoder - Aplikasi Python untuk menghasilkan encoding wajah
Menggunakan library face_recognition untuk mengekstrak fitur wajah menjadi array 128 angka float
"""

import face_recognition
import json
import sys
import os
from typing import List, Optional


def load_and_encode_face(image_path: str) -> Optional[List[float]]:
    """
    Memuat gambar dan menghasilkan encoding wajah
    
    Args:
        image_path (str): Path ke file gambar (JPEG/PNG)
        
    Returns:
        Optional[List[float]]: Array 128 angka float encoding wajah, atau None jika gagal
    """
    try:
        # Memuat gambar
        image = face_recognition.load_image_file(image_path)
        
        # Mencari lokasi wajah dalam gambar
        face_locations = face_recognition.face_locations(image)
        
        if len(face_locations) == 0:
            return None
        
        # Menghasilkan encoding untuk wajah pertama yang ditemukan
        face_encodings = face_recognition.face_encodings(image, face_locations)
        
        if len(face_encodings) == 0:
            return None
            
        # Mengkonversi numpy array ke list Python untuk serialisasi JSON
        encoding = face_encodings[0].tolist()
        
        return encoding
        
    except Exception as e:
        print(f"Error saat memproses gambar: {str(e)}", file=sys.stderr)
        return None


def main():
    """
    Fungsi utama aplikasi
    """
    # Memeriksa argumen command line
    if len(sys.argv) != 2:
        print("Penggunaan: python face_encoder.py <path_ke_foto>")
        print("Contoh: python face_encoder.py foto_wajah.jpg")
        sys.exit(1)
    
    image_path = sys.argv[1]
    
    # Memeriksa apakah file ada
    if not os.path.exists(image_path):
        print(f"Error: File '{image_path}' tidak ditemukan!", file=sys.stderr)
        sys.exit(1)
    
    # Memeriksa ekstensi file
    valid_extensions = ['.jpg', '.jpeg', '.png', '.bmp', '.tiff']
    file_extension = os.path.splitext(image_path)[1].lower()
    
    if file_extension not in valid_extensions:
        print(f"Error: Format file tidak didukung. Gunakan salah satu dari: {', '.join(valid_extensions)}", file=sys.stderr)
        sys.exit(1)
    
    print(f"Memproses gambar: {image_path}")
    
    # Menghasilkan encoding wajah
    encoding = load_and_encode_face(image_path)
    
    if encoding is None:
        print("Error: Tidak ada wajah yang terdeteksi dalam gambar!", file=sys.stderr)
        print("Pastikan:")
        print("- Gambar mengandung wajah yang jelas")
        print("- Wajah tidak terlalu kecil atau buram")
        print("- Pencahayaan cukup baik")
        sys.exit(1)
    
    # Membuat output JSON
    result = {
        "image_path": image_path,
        "face_encoding": encoding,
        "encoding_length": len(encoding),
        "status": "success"
    }
    
    # Menampilkan hasil dalam format JSON
    print(json.dumps(result, indent=2, ensure_ascii=False))
    
    print(f"\n✅ Berhasil! Encoding wajah berisi {len(encoding)} angka float.", file=sys.stderr)


if __name__ == "__main__":
    main()