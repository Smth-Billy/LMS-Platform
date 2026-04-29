# AutoCorrection AI - Smart Essay Evaluator

AutoCorrection AI adalah sebuah sistem *Learning Management System* (LMS) mini berbasis Web yang menggunakan kecerdasan buatan untuk mengoreksi jawaban ujian *essay* siswa secara otomatis, cepat, dan objektif.

Sistem ini membandingkan kesesuaian makna (semantik) antara kunci jawaban guru dan jawaban siswa menggunakan **Google Gemini API**, bukan sekadar mencocokkan kata per kata.

## Fitur Utama
* **Role-Based Access:** Terdapat pemisahan *dashboard* antara Guru (pembuat soal) dan Murid (pengerja soal).
* **AI Semantic Grading:** Penilaian *essay* otomatis dengan skor 0-100 disertai ringkasan analisis dari AI.
* **Anti-Prompt Injection:** Keamanan tingkat tinggi yang kebal terhadap manipulasi kalimat (Siswa tidak bisa memaksa AI memberi nilai 100).
* **Time-Based Access:** Siswa hanya bisa mengakses soal dengan *Token* khusus pada rentang jam ujian yang telah ditentukan Guru.
* **Arsitektur MVC:** Kode dipisah secara rapi antara logika (*Backend* Python) dan tampilan (*Frontend* HTML/Bootstrap).

## Tech Stack
* **Backend:** Python (Flask)
* **Frontend:** HTML5, CSS3, Bootstrap 5
* **Database:** SQLite3
* **AI Engine:** Google Gemini 2.5 Flash API

## Cara Menjalankan Project (Localhost)
1. **Clone repository ini:**
   ```bash
   git clone [https://github.com/alvianadiwibowo/EssayAutoCorrection-AI-Flask.git](https://github.com/alvianadiwibowo/EssayAutoCorrection-AI-Flask.git)
   cd EssayAutoCorrection-AI-Flask
2. **Buat Virtual Environment & Install Library:**
   ```bash
   python3 -m venv env
   source env/bin/activate
   pip install flask google-generativeai python-dotenv
4. **Setup Database & Jalankan Aplikasi:**
   ```bash
   python3 setup_db.py
   python3 app.py
(Catatan: Anda membutuhkan file .env berisi GEMINI_API_KEY untuk menjalankan aplikasi ini).
