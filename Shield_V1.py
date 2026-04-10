#!/usr/bin/env python3

import base64
import urllib.parse
import re
import time
import socket

def log_attack(reason):
    # كود لسحب آي بي الجهاز (المهاجم)
    try:
        hostname = socket.gethostname()
        ip_addr = socket.gethostbyname(hostname)
    except:
        ip_addr = "127.0.0.1" # آي بي افتراضي في حال التعذر

    with open("hackers_log.txt", "a") as f:
        t = time.ctime()
        # تسجيل الجريمة مع الآي بي
        f.write(f"[{t}] 🚨 ATTACKER IP: {ip_addr} | REASON: {reason}\n")
    
    print(f"📡 [SYSTEM] Attacker IP {ip_addr} has been identified and logged!")


# --- [ Al-Yasin Project: The Ultimate Shield V1 ] ---

def al_yasin_shield(input_data):
    print(f"\n[🛡️] Shield is analyzing: {input_data[:30]}...")
    time.sleep(0.5)
    
    # تحويل البيانات للحروف الكبيرة لكسر التمويه
    check = input_data.upper()
    
    # 🔟 طبقات الحماية الأسطورية:
    
    # 1. طبقة كشف الـ SQL Injection (الأوامر الأساسية)
    if any(x in check for x in ["SELECT", "UNION", "FROM", "DROP", "UPDATE"]):
        print("\a")
        log_attack("SQL Injection Attempt")

        return "❌ [BLOCK] Layer 1: SQL Injection Command Detected"

    # 2. طبقة كشف التوقيت (Time-Based)
    if "SLEEP(" in check or "BENCHMARK(" in check:

        print("\a")
        log_attack("Timing Attack Detected")

        return "❌ [BLOCK] Layer 2: Timing Attack (Sleep) Detected!"
    
    # 3. طبقة كشف الـ Bypass (التعليقات البرمجية)
    if "/**/" in check or "/*!" in check or "--" in check:
        
        print("\a")
        log_attack("Timing Attack Detected")

        return "❌ [BLOCK] Layer 3: Obfuscation/Bypass attempt!"
    
    # 4. طبقة كشف الـ XSS (حقن السكربتات)
    if "<SCRIPT>" in check or "ALERT(" in check:
        return "❌ [BLOCK] Layer 4: XSS Attack Detected!"
    
    # 5. طبقة كشف الـ Hex Encoding
    if "0X" in check:
        return "❌ [BLOCK] Layer 5: Hex-Encoded Payload Detected!"
    
    # 6. طبقة كشف التلاعب بالمسافات (Space Bypass)
    if "%20" in check and ("SELECT" in check or "UNION" in check):
        return "❌ [BLOCK] Layer 6: URL-Encoded Bypass!"
    
    # 7. طبقة كشف المحاولات المنطقية (Boolean-Based)
    if "OR 1=1" in check or "OR '1'='1'" in check:
        return "❌ [BLOCK] Layer 7: Logical Bypass (1=1) Detected!"
    
    # 8. طبقة كشف التلاعب بالأعمدة (Order By)
    if "ORDER BY" in check or "GROUP BY" in check:
        return "❌ [BLOCK] Layer 8: Database Mapping Detected!"
    
    # 9. طبقة كشف الـ Base64 (التشفير المخفي)
    if re.search(r'[A-Za-z0-9+/]{10,}==', input_data):
        return "❌ [BLOCK] Layer 9: Suspicious Base64 Content!"
    
    # 10. طبقة كشف الـ Null Byte (التسلل الصامت)
    if "%00" in check or "\x00" in check:
        return "❌ [BLOCK] Layer 10: Null Byte Injection!"

    return "✅ [SAFE] 10/10 Layers Cleared. Access Granted."

# واجهة التشغيل
print("--- [ Welcome to Al-Yasin Shield: The 10-Layer Fortress ] ---")
request = input("Enter the incoming data/URL: ")
print(al_yasin_shield(request))
import base64
import urllib.parse

# --- [ Layer 11: The Decryptor Engine ] ---
# وظيفة هذا الكود فك تشفير أي هجوم "مستتر" قبل فحصه

def universal_decryptor(encoded_data):
    try:
        # 1. فك تشفير الـ URL Encoding (مثل %20 و %27)
        decoded_url = urllib.parse.unquote(encoded_data)
        
        # 2. محاولة فك تشفير الـ Base64 (إذا كان الهكر مشفر الكود)
        try:
            # نتأكد أولاً إذا كان النص يشبه Base64
            decoded_b64 = base64.b64decode(decoded_url).decode('utf-8', errors='ignore')
        except:
            decoded_b64 = decoded_url # إذا لم يكن Base64، نكتفي بالـ URL
            
        return decoded_b64.upper()
    except Exception as e:
        return encoded_data.upper()

# --- [ تحديث وظيفة الحماية الرئيسية ] ---
# الآن نعدل الطبقة الأساسية لتستخدم المحرك الجديد

def ultimate_shield_v2(raw_input):
    # فك التشفير أولاً (كشف القناع)
    decrypted_data = universal_decryptor(raw_input)
    
    print(f"🔓 Decryptor Engine: Analyzing Hidden Code -> {decrypted_data[:40]}")
    
    # هنا ينادي الـ 10 طبقات اللي كتبناها سابقاً لفحص النص "بعد الفك"
    return al_yasin_shield(decrypted_data) 
# هذا الكود يوضع في آخر الملف تماماً
print(r"""
\033[1;32m
   _____  .__            _____     _________ .___  _______  
  /  _  \ |  |          /  _  \    \_   ___ \|   | \      \ 
 /  /_\  \|  |         /  /_\  \   /    \  \/|   | /   |   \
/    |    \  |__      /    |    \  \     \___|   |/    |    \
\____|__  /____/      \____|__  /   \______  /___|\____|__  /
        \/                    \/           \/             \/ 
     [  Fortress Edition - Created by Mohammed Al-Yasin  ]
\033[0m
""")
import time
print(f"\033[1;34m[*] System Live Since: {time.ctime()}\033[0m")

# --- [ Al-Yasin Expansion Pack: The Ultimate Upgrade ] ---

def al_yasin_upgrade(extra_data):
    # محرك فك التشفير الجديد (القوة الضاربة)
    check = extra_data.upper()
    try:
        # فحص إذا كان الهكر يستخدم تشفير Base64 لإخفاء الهجمة
        decoded = base64.b64decode(extra_data).decode('utf-8').upper()
        check += " " + decoded
    except: pass

    # تشغيل كل الطبقات القديمة والجديدة معاً
    return al_yasin_shield(check)

# تشغيل النظام المطور بلمسة واحدة
print("\033[1;36m[INFO] Al-Yasin Shield V2.0 is now merging with Legacy Layers...\033[0m")

