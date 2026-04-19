import os
from google import genai
from dotenv import load_dotenv

# 1. Load kunci rahasia dari file .env
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

# 2. Inisialisasi Klien Gemini pakai SDK terbaru
client = genai.Client(api_key=api_key)

print("Mengirim pesan ke server Google...\n")

# 3. Panggil otak Gemini (Kita pake model Gemini 2.0 atau 2.5 Flash yang lebih baru)
response = client.models.generate_content(
    model='gemini-2.5-flash',
    contents='Halo AI! Coba ceritakan satu fakta unik tentang sistem operasi Linux Fedora dalam 2 kalimat saja.'
)

print("🤖 Jawaban Gemini:")
print(response.text)