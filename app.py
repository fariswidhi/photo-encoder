#!/usr/bin/env python3
"""
Face Encoder Web Service - Flask aplikasi untuk upload foto dan mendapat encoding wajah
"""

from flask import Flask, request, jsonify, render_template, flash, redirect, url_for
import face_recognition
import os
import tempfile
from werkzeug.utils import secure_filename
from typing import List, Optional
import json

app = Flask(__name__)
app.secret_key = 'face_encoder_secret_key_2024'

# Konfigurasi upload
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'bmp', 'tiff'}
MAX_FILE_SIZE = 16 * 1024 * 1024  # 16MB

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_FILE_SIZE

# Buat folder upload jika belum ada
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


def allowed_file(filename):
    """Cek apakah file extension diizinkan"""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def encode_face_from_file(file_path: str) -> dict:
    """
    Menghasilkan encoding wajah dari file gambar
    
    Args:
        file_path (str): Path ke file gambar
        
    Returns:
        dict: Response dengan encoding atau error message
    """
    try:
        # Memuat gambar
        image = face_recognition.load_image_file(file_path)
        
        # Mencari lokasi wajah dalam gambar
        face_locations = face_recognition.face_locations(image)
        
        if len(face_locations) == 0:
            return {
                'success': False,
                'error': 'Tidak ada wajah yang terdeteksi dalam gambar',
                'suggestions': [
                    'Pastikan gambar mengandung wajah yang jelas',
                    'Wajah tidak terlalu kecil atau buram',
                    'Pencahayaan cukup baik'
                ]
            }
        
        # Menghasilkan encoding untuk wajah pertama yang ditemukan
        face_encodings = face_recognition.face_encodings(image, face_locations)
        
        if len(face_encodings) == 0:
            return {
                'success': False,
                'error': 'Gagal menghasilkan encoding wajah'
            }
            
        # Mengkonversi numpy array ke list Python untuk serialisasi JSON
        encoding = face_encodings[0].tolist()
        
        return {
            'success': True,
            'face_encoding': encoding,
            'encoding_length': len(encoding),
            'faces_detected': len(face_locations),
            'message': f'Berhasil! Encoding wajah berisi {len(encoding)} angka float.'
        }
        
    except Exception as e:
        return {
            'success': False,
            'error': f'Error saat memproses gambar: {str(e)}'
        }


@app.route('/')
def index():
    """Halaman utama dengan form upload"""
    return render_template('index.html')


@app.route('/upload', methods=['POST'])
def upload_file():
    """Endpoint untuk upload file dan mendapat encoding"""
    
    # Cek apakah ada file dalam request
    if 'file' not in request.files:
        return jsonify({
            'success': False,
            'error': 'Tidak ada file yang diupload'
        }), 400
    
    file = request.files['file']
    
    # Cek apakah file dipilih
    if file.filename == '':
        return jsonify({
            'success': False,
            'error': 'Tidak ada file yang dipilih'
        }), 400
    
    # Cek apakah file valid
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        
        # Simpan file sementara
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(file_path)
        
        try:
            # Proses encoding wajah
            result = encode_face_from_file(file_path)
            
            # Tambahkan informasi file
            result['filename'] = filename
            result['file_size'] = os.path.getsize(file_path)
            
            return jsonify(result)
            
        finally:
            # Hapus file setelah diproses
            if os.path.exists(file_path):
                os.remove(file_path)
    
    else:
        return jsonify({
            'success': False,
            'error': f'Format file tidak didukung. Gunakan: {", ".join(ALLOWED_EXTENSIONS)}'
        }), 400


@app.route('/api/encode', methods=['POST'])
def api_encode():
    """API endpoint untuk encoding (tanpa HTML response)"""
    return upload_file()


@app.route('/health')
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'service': 'Face Encoder Web Service',
        'version': '1.0.0'
    })


@app.errorhandler(413)
def too_large(e):
    """Handler untuk file terlalu besar"""
    return jsonify({
        'success': False,
        'error': f'File terlalu besar. Maksimal {MAX_FILE_SIZE // (1024*1024)}MB'
    }), 413


@app.errorhandler(500)
def internal_error(e):
    """Handler untuk internal server error"""
    return jsonify({
        'success': False,
        'error': 'Terjadi kesalahan internal server'
    }), 500


if __name__ == '__main__':
    print("🚀 Starting Face Encoder Web Service...")
    print("📁 Upload folder:", UPLOAD_FOLDER)
    print("📏 Max file size:", f"{MAX_FILE_SIZE // (1024*1024)}MB")
    print("🔗 Access at: http://localhost:8080")
    print("📋 API endpoint: http://localhost:8080/api/encode")
    
    app.run(debug=True, host='0.0.0.0', port=8080)