import os
import json # <-- Tambahan library buat baca JSON
from google import genai
from dotenv import load_dotenv

# Load kunci API
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

def koreksi_ai(kunci_jawaban, jawaban_siswa):
    prompt = f"""
    Anda adalah asisten guru yang bertugas membandingkan [Jawaban Siswa] dengan [Kunci Jawaban].
    Tugas Anda BUKAN memberikan nilai mutlak, melainkan menganalisis seberapa mirip makna kedua kalimat tersebut secara semantik.

    [Kunci Jawaban]: {kunci_jawaban}
    [Jawaban Siswa]: {jawaban_siswa}

    Berikan 3 poin penilaian:
    1. "kecocokan": Persentase kemiripan makna (0-100).
    2. "rekomendasi_nilai": Saran nilai adil (0-100).
    3. "analisis": Satu kalimat penjelasan singkat untuk membantu guru.

    ATURAN SANGAT KETAT: Output HARUS berupa format JSON murni persis seperti ini tanpa awalan kata apapun dan tanpa blockquote markdown (```json):
    {{"kecocokan": 95, "rekomendasi_nilai": 100, "analisis": "Siswa memahami inti peristiwa dengan sangat baik."}}
    """
    
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=prompt
    )
    
    # AI kadang bandel ngasih awalan ```json, kita bersihin dulu biar aman
    clean_text = response.text.replace("```json", "").replace("```", "").strip()
    
    # Ubah teks AI jadi Data Dictionary Python
    return json.loads(clean_text)

def cetak_hasil(hasil_json):
    print("📊 Hasil AI:")
    print(f"   🎯 Kecocokan       : {hasil_json['kecocokan']}%")
    print(f"   📝 Rekomendasi Nilai: {hasil_json['rekomendasi_nilai']}")
    print(f"   💡 Analisis        : {hasil_json['analisis']}\n")

# ==========================================
# BAGIAN SIMULASI UJIAN
# ==========================================

print("=== 🤖 SIMULASI AI AUTO-GRADER V2.1 ===")

kunci = "Proklamasi kemerdekaan Indonesia dibacakan oleh Ir. Soekarno didampingi oleh Drs. Mohammad Hatta pada tanggal 17 Agustus 1945."
print(f"KUNCI JAWABAN GURU:\n'{kunci}'\n")

print("-" * 50)

# KASUS 1
siswa_a = "Bung Karno dan Bung Hatta memproklamasikan kemerdekaan RI di tanggal 17 agustus 1945."
print(f"🧑‍🎓 Jawaban Siswa A: '{siswa_a}'")
print("⏳ AI sedang menganalisis...")
hasil_a = koreksi_ai(kunci, siswa_a)
cetak_hasil(hasil_a)

print("-" * 50)

# KASUS 2
siswa_b = "Mas Amba dan Mas Furad menjahit bendera merah putih."
print(f"🧑‍🎓 Jawaban Siswa B: '{siswa_b}'")
print("⏳ AI sedang menganalisis...")
hasil_b = koreksi_ai(kunci, siswa_b)
cetak_hasil(hasil_b)