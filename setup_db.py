import sqlite3
import os

# 1. Hapus brankas lama karena strukturnya berubah total
if os.path.exists('sekolah.db'):
    os.remove('sekolah.db')

conn = sqlite3.connect('sekolah.db')
cursor = conn.cursor()

# Tabel Akun (Tetap)
cursor.execute('''CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT, username TEXT UNIQUE, password TEXT, role TEXT, kelas TEXT)''')

# Tabel Ujian (Sekarang cuma nyimpen Token, Mapel, dan Jam. Soalnya dipindah!)
cursor.execute('''CREATE TABLE ujian (
    id INTEGER PRIMARY KEY AUTOINCREMENT, token TEXT UNIQUE, mata_pelajaran TEXT, jam_mulai TEXT, jam_selesai TEXT  )''')

# Tabel Detail Soal (BARU! 1 Token bisa punya banyak soal)
cursor.execute('''CREATE TABLE soal_ujian (
    id INTEGER PRIMARY KEY AUTOINCREMENT, token_ujian TEXT, nomor_soal INTEGER, pertanyaan TEXT, kunci_jawaban TEXT)''')

# Tabel Jawaban Siswa (Di-upgrade biar tau ini jawaban untuk soal nomor berapa)
cursor.execute('''CREATE TABLE jawaban_siswa (
    id INTEGER PRIMARY KEY AUTOINCREMENT, token_ujian TEXT, username TEXT, kelas TEXT, nomor_soal INTEGER, jawaban TEXT,
    status TEXT DEFAULT 'Belum Dikoreksi', kecocokan INTEGER, rekomendasi_nilai INTEGER, analisis TEXT)''')

# Masukin Data Akun Default
cursor.execute("INSERT INTO users (username, password, role, kelas) VALUES ('guru_bima', '123', 'guru', 'Guru')")
cursor.execute("INSERT INTO users (username, password, role, kelas) VALUES ('guru_jaki', '123', 'guru', 'Guru')")
cursor.execute("INSERT INTO users (username, password, role, kelas) VALUES ('guru_raka', '123', 'guru', 'Guru')")
cursor.execute("INSERT INTO users (username, password, role, kelas) VALUES ('guru_miraj', '123', 'guru', 'Guru')")
cursor.execute("INSERT INTO users (username, password, role, kelas) VALUES ('guru_alfin', '123', 'guru', 'Guru')")
cursor.execute("INSERT INTO users (username, password, role, kelas) VALUES ('guru_hamid', '123', 'guru', 'Guru')")
cursor.execute("INSERT INTO users (username, password, role, kelas) VALUES ('guru_bila', '123', 'guru', 'Guru')")
cursor.execute("INSERT INTO users (username, password, role, kelas) VALUES ('guru_faisal', '123', 'guru', 'Guru')")
cursor.execute("INSERT INTO users (username, password, role, kelas) VALUES ('faisal1', '123', 'murid', 'TKJ 1')")
cursor.execute("INSERT INTO users (username, password, role, kelas) VALUES ('faisal2', '123', 'murid', 'TKJ 2')")
cursor.execute("INSERT INTO users (username, password, role, kelas) VALUES ('bila1', '123', 'murid', 'TKJ 1')")
cursor.execute("INSERT INTO users (username, password, role, kelas) VALUES ('bila2', '123', 'murid', 'TKJ 2')")
cursor.execute("INSERT INTO users (username, password, role, kelas) VALUES ('bima1', '123', 'murid', 'TKJ 1')")
cursor.execute("INSERT INTO users (username, password, role, kelas) VALUES ('bima2', '123', 'murid', 'TKJ 2')")
cursor.execute("INSERT INTO users (username, password, role, kelas) VALUES ('raka1', '123', 'murid', 'TKJ 1')")
cursor.execute("INSERT INTO users (username, password, role, kelas) VALUES ('raka2', '123', 'murid', 'TKJ 2')")
cursor.execute("INSERT INTO users (username, password, role, kelas) VALUES ('jaki1', '123', 'murid', 'TKJ 1')")
cursor.execute("INSERT INTO users (username, password, role, kelas) VALUES ('jaki2', '123', 'murid', 'TKJ 2')")
cursor.execute("INSERT INTO users (username, password, role, kelas) VALUES ('alfin1', '123', 'murid', 'TKJ 1')")
cursor.execute("INSERT INTO users (username, password, role, kelas) VALUES ('alfin2', '123', 'murid', 'TKJ 2')")
cursor.execute("INSERT INTO users (username, password, role, kelas) VALUES ('miraj1', '123', 'murid', 'TKJ 1')")
cursor.execute("INSERT INTO users (username, password, role, kelas) VALUES ('miraj2', '123', 'murid', 'TKJ 2')")
cursor.execute("INSERT INTO users (username, password, role, kelas) VALUES ('hamid1', '123', 'murid', 'TKRO 1')")
cursor.execute("INSERT INTO users (username, password, role, kelas) VALUES ('hamid2', '123', 'murid', 'TKRO 2')")

conn.commit()
conn.close()
print("✅ Database V3 (Multi-Soal & Grup Siswa) berhasil dibangun!")