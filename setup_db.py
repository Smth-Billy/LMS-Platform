import sqlite3
import os

# Hapus database lama biar strukturnya ke-refresh total
if os.path.exists('sekolah.db'):
    os.remove('sekolah.db')

conn = sqlite3.connect('sekolah.db')
cursor = conn.cursor()

# 1. Tabel Users
cursor.execute('''CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT, username TEXT UNIQUE, password TEXT, role TEXT, kelas TEXT)''')

# 2. Tabel Ujian
# Tambahin kolom 'pembuat TEXT' di tabel ujian
cursor.execute('''CREATE TABLE ujian (
    id INTEGER PRIMARY KEY AUTOINCREMENT, 
    token TEXT UNIQUE, 
    mata_pelajaran TEXT, 
    jam_mulai TEXT, 
    jam_selesai TEXT,
    pembuat TEXT
)''')

# 3. TABEL BARU: Materi PDF
cursor.execute('''CREATE TABLE materi (
    id INTEGER PRIMARY KEY AUTOINCREMENT, 
    judul TEXT, 
    nama_file TEXT, 
    mata_pelajaran TEXT,
    tanggal_upload TIMESTAMP DEFAULT CURRENT_TIMESTAMP)''')

# 4. UPGRADE TABEL: Soal Ujian (Sekarang support tipe_soal dan opsi A-D jika PG)
cursor.execute('''CREATE TABLE soal_ujian (
    id INTEGER PRIMARY KEY AUTOINCREMENT, 
    token_ujian TEXT, 
    nomor_soal INTEGER,
    tipe_soal TEXT,       -- Berisi 'pg' atau 'essay'
    pertanyaan TEXT, 
    opsi_a TEXT,          -- Kosong jika tipe_soal 'essay'
    opsi_b TEXT, 
    opsi_c TEXT, 
    opsi_d TEXT, 
    kunci_jawaban TEXT)''')

# 5. Tabel Jawaban Siswa
cursor.execute('''CREATE TABLE jawaban_siswa (
    id INTEGER PRIMARY KEY AUTOINCREMENT, token_ujian TEXT, username TEXT, kelas TEXT, nomor_soal INTEGER, jawaban TEXT,
    status TEXT DEFAULT 'Belum Dikoreksi', kecocokan INTEGER, rekomendasi_nilai INTEGER, analisis TEXT)''')

# Insert Data Akun Default buat Testing
cursor.execute("INSERT INTO users (username, password, role, kelas) VALUES ('guru_bima', '123', 'guru', 'Guru')")
cursor.execute("INSERT INTO users (username, password, role, kelas) VALUES ('guru_hamid', '123', 'guru', 'Guru')")
cursor.execute("INSERT INTO users (username, password, role, kelas) VALUES ('faisal1', '123', 'murid', 'TKJ 1')")
cursor.execute("INSERT INTO users (username, password, role, kelas) VALUES ('bila1', '123', 'murid', 'TKJ 1')")
cursor.execute("INSERT INTO users (username, password, role, kelas) VALUES ('hamid1', '123', 'murid', 'TKRO 1')")

conn.commit()
conn.close()
print("✅ Database Mini-LMS Berhasil Diperbarui!")