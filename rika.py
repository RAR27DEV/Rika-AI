import speech_recognition as sr
import pyttsx3
import pywhatkit
import pyautogui
import os
import time
import random
import re
import psutil   
import difflib  

# --- KONFIGURASI LAYAR & POSISI (PENTING) ---
NAMA_AI = "rika"
PATH_VIDEO_LOCAL = r"C:\Users\RAR27\Videos"

# KOORDINAT TOMBOL SKIP IKLAN (Resolusi 1920x1080)
# Jika meleset, sesuaikan angka ini. 
# Cara cek: Print Screen, paste di Paint, lihat angka koordinat di pojok kiri bawah Paint.
X_IKLAN = 1402 
Y_IKLAN = 876

# --- SETUP SUARA (TTS) ---
engine = pyttsx3.init()
voices = engine.getProperty('voices')
try:
    engine.setProperty('voice', voices[1].id) 
except:
    pass
engine.setProperty('rate', 160) 

def bicara(teks):
    print(f"Rika: {teks}")
    engine.say(teks)
    engine.runAndWait()

# --- HELPER: ANIMASI MOUSE & KETIKAN ---
def anim_mouse(tujuan="tengah"):
    """
    Menggerakkan mouse secara visual ke target tertentu.
    """
    w, h = pyautogui.size() # Ambil ukuran layar otomatis
    
    x, y = pyautogui.position() # Default posisi sekarang
    
    if tujuan == "tengah":
        # Untuk Pause/Play (Tengah Layar)
        x, y = w / 2, h / 2
        
    elif tujuan == "iklan":
        # Ke tombol Skip Iklan (Diambil dari Konfigurasi di atas)
        x, y = X_IKLAN, Y_IKLAN
        
    elif tujuan == "pojok_kanan_atas":
        # Tombol Close Window
        x, y = w - 20, 20
        
    elif tujuan == "pojok_kiri_bawah":
        # Tombol Start
        x, y = 20, h - 20

    # Gerakkan mouse dengan durasi random (0.5 - 1 detik) agar terlihat natural
    pyautogui.moveTo(x, y, duration=random.uniform(0.5, 0.9))

def anim_ketik(teks):
    for huruf in teks:
        pyautogui.write(huruf)
        time.sleep(random.uniform(0.05, 0.15)) 

# --- HELPER: KOREKSI TYPO ---
def koreksi_typo(teks):
    kamus = {
        "amba tulang": "ambatulam",
        "marikan": "matikan", # TYPO BARU DITAMBAHKAN
        "mari kan": "matikan",
        "hamba tulang": "ambatulam",
        "tika": "rika",
        "buka diskot": "buka discord",
        "palaran": "valorant",
        "baloran": "valorant",
        "valoran": "valorant",
        "tutup palaran": "tutup valorant",
        "kipas angin": "skip iklan",  # Kadang 'skip iklan' terdengar aneh
        "skip plan": "skip iklan",
        "lewati": "skip iklan"
    }
    for salah, benar in kamus.items():
        if salah in teks:
            teks = teks.replace(salah, benar)
    return teks

# --- FITUR 1: WHATSAPP (VISUAL) ---
def kirim_wa_visual(perintah_full):
    pola = r"ke\s+(.+?)\s+(?:pesannya|isinya|bilang|tulis)\s+(.+)"
    hasil = re.search(pola, perintah_full)

    if hasil:
        nama = hasil.group(1)
        pesan = hasil.group(2)
        
        bicara(f"Siap. Lepas mouse, mengetik ke {nama}.")
        
        pyautogui.press('win')
        time.sleep(1)
        anim_ketik("chrome")
        time.sleep(0.5)
        pyautogui.press('enter')
        time.sleep(2) 
        
        pyautogui.hotkey('ctrl', 'l')
        time.sleep(0.5)
        anim_ketik("web.whatsapp.com")
        pyautogui.press('enter')
        
        bicara("Menunggu loading...")
        time.sleep(8) 
        
        pyautogui.hotkey('ctrl', 'alt', '/')
        time.sleep(1.5)
        
        anim_ketik(nama)
        time.sleep(1.5)
        pyautogui.press('enter') 
        
        time.sleep(1)
        anim_ketik(pesan)
        time.sleep(0.5)
        pyautogui.press('enter')
        
        bicara("Terkirim.")
    else:
        bicara("Format salah. Ucapkan: Kirim WA ke [nama] isinya [pesan].")

# --- FITUR 2: DISCORD ---
def kirim_discord(perintah_full):
    if " ke " in perintah_full and " pesannya " in perintah_full:
        bagian = perintah_full.split(" ke ")[1]
        nama = bagian.split(" pesannya ")[0]
        pesan = bagian.split(" pesannya ")[1]
        
        bicara(f"Membuka Discord untuk {nama}...")
        
        pyautogui.press('win')
        time.sleep(1)
        anim_ketik("discord")
        time.sleep(1)
        pyautogui.press('enter')
        time.sleep(5) 
        
        pyautogui.hotkey('ctrl', 'k')
        time.sleep(1)
        anim_ketik(nama)
        time.sleep(1.5)
        pyautogui.press('enter')
        
        time.sleep(1)
        anim_ketik(pesan)
        pyautogui.press('enter')
        bicara("Selesai.")
    else:
        bicara("Format Discord salah.")

# --- FITUR 3: TUTUP APP CERDAS ---
def tutup_aplikasi_cerdas(nama_app_lisan):
    bicara(f"Mencari proses {nama_app_lisan}...")
    
    mapping = {
        "valorant": "VALORANT-Win64-Shipping.exe",
        "chrome": "chrome.exe",
        "discord": "Discord.exe",
        "notepad": "notepad.exe",
        "steam": "steam.exe"
    }

    target_exe = None
    if nama_app_lisan in mapping:
        target_exe = mapping[nama_app_lisan]
    else:
        semua_proses = []
        for proc in psutil.process_iter(['name']):
            try:
                if proc.info['name']:
                    semua_proses.append(proc.info['name'].lower())
            except:
                pass
        
        mirip = difflib.get_close_matches(nama_app_lisan, semua_proses, n=1, cutoff=0.5)
        if mirip:
            target_exe = mirip[0]

    if target_exe:
        nama_bersih = target_exe.replace(".exe", "")
        bicara(f"Menutup {nama_bersih}...")
        os.system(f"taskkill /f /im {target_exe}")
        os.system(f"taskkill /f /im {nama_bersih}.exe") 
    else:
        bicara(f"Tidak ketemu aplikasi {nama_app_lisan}.")

# --- FITUR 4: YOUTUBE & SKIP IKLAN ---
def kontrol_youtube(perintah):
    if "skip" in perintah or "lewati" in perintah or "iklan" in perintah:
        bicara("Mengklik lewati iklan.")
        # Gerakkan mouse ke koordinat X_IKLAN, Y_IKLAN
        anim_mouse("iklan") 
        time.sleep(0.2)
        pyautogui.click() # Klik kiri
        
        # Kembalikan mouse ke tengah agar tidak mengganggu video
        anim_mouse("tengah") 
        
    elif "pause" in perintah or "jeda" in perintah or "stop" in perintah:
        bicara("Pause.")
        anim_mouse("tengah")
        pyautogui.click()
        
    elif "lanjut" in perintah or "next" in perintah:
        bicara("Next video.")
        anim_mouse("tengah")
        pyautogui.hotkey('shift', 'n')
        
    elif "tutup video" in perintah:
        bicara("Menutup tab.")
        anim_mouse("pojok_kanan_atas")
        pyautogui.hotkey('ctrl', 'w')

def cari_video_lokal(judul):
    bicara(f"Mencari {judul}...")
    found = False
    if os.path.exists(PATH_VIDEO_LOCAL):
        for root, dirs, files in os.walk(PATH_VIDEO_LOCAL):
            for file in files:
                if judul in file.lower():
                    os.startfile(os.path.join(root, file))
                    bicara("Memutar video.")
                    found = True
                    break
            if found: break
    if not found:
        bicara("Mencari di YouTube.")
        pywhatkit.playonyt(judul)

# --- MAIN LOOP ---
def dengar_perintah():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("\n[Mendengarkan...]")
        r.energy_threshold = 500
        r.pause_threshold = 0.8
        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=8)
            print("[Mengenali...]")
            query = r.recognize_google(audio, language='id-ID').lower()
            query = koreksi_typo(query)
            print(f"Anda: {query}")
            return query
        except:
            return ""

if __name__ == "__main__":
    time.sleep(3)

    os.system('cls')
    bicara("Rika Siap Tuan. Apa yang mau di lakukan hari ini tuan?.")
    
    # DEBUG POSISI MOUSE (Optional: Nyalakan ini jika ingin cek koordinat)
    # print("Posisi mouse sekarang:", pyautogui.position())
    
    while True:
        query = dengar_perintah()
        if not query: continue

        if "kirim wa" in query:
            kirim_wa_visual(query)
            
        elif "kirim discord" in query:
            kirim_discord(query)

        # Cek perintah Youtube (termasuk skip iklan)
        elif any(x in query for x in ["pause", "jeda", "next", "lanjut", "tutup video", "skip", "lewati", "iklan"]):
            kontrol_youtube(query)

        elif "buka video" in query:
            judul = query.replace("buka video", "").strip()
            cari_video_lokal(judul)

        elif "tutup" in query and "video" not in query and "semua" not in query:
            target = query.replace("tutup", "").strip()
            tutup_aplikasi_cerdas(target)

        elif "buka" in query:
            target = query.replace("buka", "").strip()
            bicara(f"Membuka {target}")
            pyautogui.press('win')
            time.sleep(0.5)
            pyautogui.write(target)
            pyautogui.press('enter')

        # PRIORITASKAN "TUTUP SEMUA" SEBELUM "TUTUP APP"
        elif "tutup semua" in query: 
            bicara("Tutup paksa window."); 
            for _ in range(3): pyautogui.hotkey('alt', 'f4'); time.sleep(0.5)

        # Baru cek tutup aplikasi biasa
        elif "tutup" in query and "video" not in query:
            tutup_aplikasi_cerdas(query.replace("tutup", "").strip())
            
        elif "matikan komputer" in query or "shutdown" in query:
            bicara("Mematikan komputer. Dadah."); anim_mouse("pojok_kiri_bawah"); time.sleep(1)
            os.system("shutdown /s /t 5")

        elif "keluar" in query:
            bicara("Off.")
            break