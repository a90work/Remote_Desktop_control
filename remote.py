# from flask import Flask, render_template_string, request, jsonify, send_file, session, redirect, url_for
# import os
# import platform
# import pyautogui
# import psutil
# import subprocess
# import io
# import cv2
# import numpy as np

# app = Flask(__name__)
# app.secret_key = "matrix_super_secret_key_1389" # یک کلید دلخواه برای امنیت Sessionها

# # 🔐 مشخصات ورود به پنل اختصاصی شما
# ADMIN_USERNAME = "alireza"
# ADMIN_PASSWORD = "1390" # این رمز را به دلخواه خودت عوض کن

# HTML_TEMPLATE = """
# <!DOCTYPE html>
# <html lang="fa">
# <head>
#     <meta charset="UTF-8">
#     <meta name="viewport" content="width=device-width, initial-scale=1.0">
#     <title>Matrix OS - V3.0 (Advanced)</title>
#     <style>
#         :root { --neon: #00ffcc; --bg: #050811; --card-bg: #0d1527; }
#         body { background-color: var(--bg); color: var(--neon); font-family: 'Courier New', monospace; text-align: center; padding: 15px; direction: rtl; }
#         .container { max-width: 600px; margin: 0 auto; }
#         .card { background: var(--card-bg); border: 1px solid var(--neon); padding: 20px; border-radius: 12px; box-shadow: 0 0 20px rgba(0, 255, 204, 0.15); margin-bottom: 20px; text-align: right; }
#         h1, h3 { text-align: center; color: #fff; text-shadow: 0 0 10px var(--neon); }
#         .btn { display: inline-block; width: 100%; box-sizing: border-box; padding: 12px; margin: 8px 0; border: 1px solid var(--neon); background: transparent; color: var(--neon); font-size: 15px; font-weight: bold; cursor: pointer; transition: 0.3s; border-radius: 6px; }
#         .btn:hover { background: var(--neon); color: var(--bg); box-shadow: 0 0 15px var(--neon); }
#         .btn-red { border-color: #ff3366; color: #ff3366; }
#         .btn-red:hover { background: #ff3366; color: var(--bg); box-shadow: 0 0 15px #ff3366; }
#         .grid { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }
#         .live-screen { width: 100%; border: 1px solid var(--neon); border-radius: 6px; margin-top: 10px; }
#         .stat-bar { background: #1a263f; height: 15px; border-radius: 10px; overflow: hidden; margin-top: 5px; border: 1px solid #1f355e; }
#         .stat-fill { background: var(--neon); height: 100%; width: 0%; transition: width 1s; }
#         textarea, input[type="text"] { width: 100%; box-sizing: border-box; background: #111b30; border: 1px solid var(--neon); color: #fff; padding: 10px; border-radius: 6px; font-family: monospace; margin-top: 5px; }
#         .terminal-output { background: #020408; border: 1px solid #555; color: #00ff00; padding: 10px; border-radius: 6px; height: 150px; overflow-y: auto; text-align: left; direction: ltr; white-space: pre-wrap; font-size: 12px; margin-top: 8px; }
#     </style>
# </head>
# <body>
#     <div class="container">
#         <h1>⚡ MATRIX COMMAND CENTER V3.0</h1>
        
#         <div class="card">
#             <h3>📺 پخش زنده دسکتاپ</h3>
#             <img src="/screen.live" id="liveView" class="live-screen" alt="Connecting...">
#             <button class="btn" onclick="toggleLive(this)">⏸ متوقف کردن پخش زنده</button>
#         </div>

#         <div class="card">
#             <h3>📊 وضعیت سیستم</h3>
#             <div>مصرف پردازنده (CPU): <span id="cpu_txt">0%</span></div>
#             <div class="stat-bar"><div id="cpu_bar" class="stat-fill"></div></div>
#             <br>
#             <div>مصرف حافظه (RAM): <span id="ram_txt">0%</span></div>
#             <div class="stat-bar"><div id="ram_bar" class="stat-fill"></div></div>
#         </div>

#         <div class="card">
#             <h3>💻 ترمینال اختصاصی (CMD)</h3>
#             <input type="text" id="cmdInput" placeholder="دستور هکری یا سیستمی را وارد کنید... (مثلا ipconfig)">
#             <button class="btn" onclick="sendCMD()">🚀 اجرای دستور</button>
#             <div id="cmdOutput" class="terminal-output">Ready for commands...</div>
#         </div>

#         <div class="card">
#             <h3>🕹 فرامین سریع مدیا و قدرت</h3>
#             <div class="grid">
#                 <button class="btn" onclick="runAction('/media/volumeup')">🔊 ولوم بالا</button>
#                 <button class="btn" onclick="runAction('/media/volumedown')">🔉 ولوم پایین</button>
#                 <button class="btn" onclick="runAction('/media/playpause')">⏯ پخش/توقف آهنگ</button>
#                 <button class="btn" onclick="runAction('/lock')">🔒 قفل سیستم</button>
#             </div>
#             <button class="btn btn-red" onclick="runAction('/shutdown')">🔌 خاموش کردن سیستم</button>
#         </div>
#     </div>

#     <script>
#         let liveInterval = setInterval(refreshScreen, 3000);
#         setInterval(refreshStats, 3000);

#         function refreshScreen() {
#             document.getElementById('liveView').src = '/screen.live?t=' + Date.now();
#         }

#         function toggleLive(btn) {
#             if (liveInterval) {
#                 clearInterval(liveInterval);
#                 liveInterval = null;
#                 btn.innerText = "▶️ فعال کردن پخش زنده";
#             } else {
#                 liveInterval = setInterval(refreshScreen, 3000);
#                 btn.innerText = "⏸ متوقف کردن پخش زنده";
#             }
#         }

#         function refreshStats() {
#             fetch('/stats').then(res => res.json()).then(data => {
#                 document.getElementById('cpu_txt').innerText = data.cpu + '%';
#                 document.getElementById('cpu_bar').style.width = data.cpu + '%';
#                 document.getElementById('ram_txt').innerText = data.ram + '%';
#                 document.getElementById('ram_bar').style.width = data.ram + '%';
#             });
#         }

#         function sendCMD() {
#             let cmd = document.getElementById('cmdInput').value;
#             let outputDiv = document.getElementById('cmdOutput');
#             outputDiv.innerText = "Executing...";
            
#             fetch('/terminal', {
#                 method: 'POST',
#                 headers: {'Content-Type': 'application/json'},
#                 body: JSON.stringify({command: cmd})
#             }).then(res => res.json()).then(data => {
#                 outputDiv.innerText = data.output;
#             });
#         }

#         function runAction(route) {
#             fetch(route).then(res => res.json()).then(data => {
#                 if(data.status) alert(data.status);
#             });
#         }
#     </script>
# </body>
# </html>
# """

# LOGIN_TEMPLATE = """
# <!DOCTYPE html>
# <html lang="fa">
# <head>
#     <meta charset="UTF-8">
#     <meta name="viewport" content="width=device-width, initial-scale=1.0">
#     <title>Matrix - Login</title>
#     <style>
#         body { background-color: #050811; color: #00ffcc; font-family: monospace; text-align: center; padding-top: 100px; direction: rtl; }
#         .login-box { display: inline-block; background: #0d1527; padding: 30px; border: 1px solid #00ffcc; border-radius: 8px; box-shadow: 0 0 20px #00ffcc44; }
#         input { display: block; width: 200px; margin: 10px auto; padding: 10px; background: #111b30; border: 1px solid #00ffcc; color: white; border-radius: 4px; text-align: center;}
#         .btn { padding: 10px 20px; background: transparent; border: 1px solid #00ffcc; color: #00ffcc; cursor: pointer; font-weight: bold;}
#         .btn:hover { background: #00ffcc; color: #050811; }
#     </style>
# </head>
# <body>
#     <div class="login-box">
#         <h2>🔒 ورود به هسته ماتریس</h2>
#         <form method="POST" action="/login">
#             <input type="text" name="username" placeholder="نام کاربری" required>
#             <input type="password" name="password" placeholder="رمز عبور" required>
#             <button type="submit" class="btn">احراز هویت</button>
#         </form>
#     </div>
# </body>
# </html>
# """

# # فیلتر امنیت برای چک کردن لاگین بودن کلاینت
# def is_logged_in():
#     return session.get('logged_in') == True

# @app.route('/')
# def index():
#     if not is_logged_in():
#         return render_template_string(LOGIN_TEMPLATE)
#     return render_template_string(HTML_TEMPLATE)

# @app.route('/login', methods=['POST'])
# def login():
#     username = request.form.get('username')
#     password = request.form.get('password')
#     if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
#         session['logged_in'] = True
#         return redirect(url_for('index'))
#     return "❌ دسترسی غیرمجاز! رمز عبور اشتباه است."

# @app.route('/screen.live')
# def live_screen():
#     if not is_logged_in(): return "Unauthorized", 403
#     # اسکرین‌شات پرسرعت و بهینه‌سازی شده با OpenCV
#     screenshot = pyautogui.screenshot()
#     frame = np.array(screenshot)
#     frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
    
#     # فشرده‌سازی عکس برای اینکه حجم داده کم شود و توی شبکه موبایل سریع لود شود
#     _, buffer = cv2.imencode('.jpg', frame, [cv2.IMWRITE_JPEG_QUALITY, 50])
#     io_buf = io.BytesIO(buffer)
#     return send_file(io_buf, mimetype='image/jpeg')

# @app.route('/stats')
# def stats():
#     if not is_logged_in(): return jsonify({"error": "Unauthorized"}), 403
#     return jsonify({
#         "cpu": psutil.cpu_percent(),
#         "ram": psutil.virtual_memory().percent
#     })

# @app.route('/terminal', methods=['POST'])
# def terminal():
#     if not is_logged_in(): return jsonify({"error": "Unauthorized"}), 403
#     data = request.get_json()
#     command = data.get('command', '')
#     try:
#         # اجرای دستور کامپایلر در پس‌زمینه و بازگرداندن پاسخ به گوشی
#         output = subprocess.check_output(command, shell=True, stderr=subprocess.STDOUT, text=True, timeout=10)
#     except Exception as e:
#         output = str(e)
#     return jsonify({"output": output})

# @app.route('/media/<action>')
# def media_control(action):
#     if not is_logged_in(): return "Unauthorized", 403
#     if action == "volumeup": pyautogui.press("volumeup")
#     elif action == "volumedown": pyautogui.press("volumedown")
#     elif action == "playpause": pyautogui.press("playpause")
#     return jsonify({"success": True})

# @app.route('/lock')
# def lock_pc():
#     if not is_logged_in(): return "Unauthorized", 403
#     if platform.system() == "Windows":
#         os.system("rundll32.exe user32.dll,LockWorkStation")
#     return jsonify({"status": "سیستم قفل شد"})

# @app.route('/shutdown')
# def shutdown():
#     if not is_logged_in(): return "Unauthorized", 403
#     if platform.system() == "Windows":
#         os.system("shutdown /s /t 1")
#     return jsonify({"status": "دستور پاور صادر شد"})

# if __name__ == '__main__':
#     app.run(host='0.0.0.0', port=5000)




from flask import Flask, render_template_string, request, jsonify, send_file, session, redirect, url_for
import os
import platform
import pyautogui
import psutil
import subprocess
import io
import cv2
import numpy as np
import pyttsx3
import webbrowser

app = Flask(__name__)
app.secret_key = "matrix_ultra_secure_key_2026"

# 🔐 احراز هویت پانل
ADMIN_USERNAME = "alireza"
ADMIN_PASSWORD = "1390"

# موتور سخنگوی سیستم (Text-to-Speech)
def speak_text(text):
    try:
        engine = pyttsx3.init()
        engine.say(text)
        engine.runAndWait()
    except:
        pass

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="fa">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Matrix OS - Elite V4.0</title>
    <style>
        :root { --neon: #00ffcc; --bg: #030712; --card-bg: #0b1329; --alert: #ff3366; }
        body { background-color: var(--bg); color: var(--neon); font-family: 'Courier New', monospace; text-align: center; padding: 15px; direction: rtl; }
        .container { max-width: 600px; margin: 0 auto; }
        .card { background: var(--card-bg); border: 1px solid var(--neon); padding: 20px; border-radius: 12px; box-shadow: 0 0 25px rgba(0, 255, 204, 0.15); margin-bottom: 20px; text-align: right; position: relative; overflow: hidden; }
        h1, h3 { text-align: center; color: #fff; text-shadow: 0 0 15px var(--neon); margin-top: 5px; }
        .btn { display: inline-block; width: 100%; box-sizing: border-box; padding: 12px; margin: 8px 0; border: 1px solid var(--neon); background: transparent; color: var(--neon); font-size: 15px; font-weight: bold; cursor: pointer; transition: 0.3s; border-radius: 6px; }
        .btn:hover { background: var(--neon); color: var(--bg); box-shadow: 0 0 15px var(--neon); }
        .btn-red { border-color: var(--alert); color: var(--alert); }
        .btn-red:hover { background: var(--alert); color: #fff; box-shadow: 0 0 15px var(--alert); }
        .grid { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }
        .live-screen { width: 100%; border: 1px solid var(--neon); border-radius: 6px; margin-top: 10px; background: #000; }
        .stat-bar { background: #111b35; height: 12px; border-radius: 10px; overflow: hidden; margin-top: 5px; border: 1px solid #1e2d5a; }
        .stat-fill { background: var(--neon); height: 100%; width: 0%; transition: width 0.5s; }
        input[type="text"] { width: 100%; box-sizing: border-box; background: #070d1e; border: 1px solid var(--neon); color: #fff; padding: 12px; border-radius: 6px; font-family: monospace; margin-top: 5px; font-size: 14px; }
        .terminal-output { background: #020408; border: 1px solid #222; color: #33ff33; padding: 12px; border-radius: 6px; height: 140px; overflow-y: auto; text-align: left; direction: ltr; white-space: pre-wrap; font-size: 12px; margin-top: 8px; font-family: monospace; }
        .alert-active { border-color: var(--alert) !important; box-shadow: 0 0 25px rgba(255, 51, 102, 0.3) !important; }
    </style>
</head>
<body>
    <div class="container">
        <h1>⚡ MATRIX ELITE OS V4.0</h1>
        
        <div class="card">
            <h3>📺 دیده‌بانی زنده دسکتاپ</h3>
            <img src="/screen.live" id="liveView" class="live-screen" alt="در حال اتصال به منبع تصویری...">
            <button class="btn" onclick="toggleLive(this)">⏸ متوقف کردن پایش زنده</button>
        </div>

        <div class="card" id="statusCard">
            <h3>📊 آنالیز حیاتی سیستم</h3>
            <div>میزان بار پردازنده (CPU): <span id="cpu_txt">0%</span></div>
            <div class="stat-bar"><div id="cpu_bar" class="stat-fill"></div></div>
            <br>
            <div>اشغال حافظه موقت (RAM): <span id="ram_txt">0%</span></div>
            <div class="stat-bar"><div id="ram_bar" class="stat-fill"></div></div>
            <br>
            <div>منبع تغذیه و باتری: <span id="bat_txt">در حال محاسبه...</span></div>
        </div>

        <div class="card">
            <h3>🔊 سیستم صوتی و مرورگر دستیار</h3>
            <input type="text" id="ttsInput" placeholder="متنی بنویسید تا لپ‌تاپ آن را با صدای بلند بخواند...">
            <button class="btn" onclick="sendTTS()">🗣 پخش صدا روی لپ‌تاپ</button>
            <hr style="border: 0.5px solid #1a2a4a; margin: 15px 0;">
            <input type="text" id="urlInput" placeholder="لینک سایت پاپ‌آپ (مثلاً https://youtube.com)">
            <button class="btn" onclick="openURL()">🌐 باز کردن مرورگر از راه دور</button>
        </div>

        <div class="card">
            <h3>💻 خط فرمان مرکزی (CMD)</h3>
            <input type="text" id="cmdInput" placeholder="دستور سیستمی مورد نظر را وارد کنید...">
            <button class="btn" onclick="sendCMD()">🚀 EXECUTING</button>
            <div id="cmdOutput" class="terminal-output">Matrix Kernel Status: Online...</div>
        </div>

        <div class="card">
            <h3>🕹 داشبورد فرامین سخت‌افزاری</h3>
            <div class="grid">
                <button class="btn" onclick="runAction('/media/volumeup')">🔊 افزایش صدا</button>
                <button class="btn" onclick="runAction('/media/volumedown')">🔉 کاهش صدا</button>
                <button class="btn" onclick="runAction('/media/mute')">🔇 قطع صدا</button>
                <button class="btn" onclick="runAction('/lock')">🔒 قفل فوری ویندوز</button>
            </div>
            <button class="btn btn-red" onclick="runAction('/shutdown')">🔌 سیستم تهاجمی: خاموش کردن کامپیوتر</button>
        </div>
    </div>

    <script>
        let liveInterval = setInterval(refreshScreen, 2000); // آپدیت تصویر هر ۲ ثانیه برای زنده بودن بیشتر
        setInterval(refreshStats, 3000);

        function refreshScreen() {
            document.getElementById('liveView').src = '/screen.live?t=' + Date.now();
        }

        function toggleLive(btn) {
            if (liveInterval) {
                clearInterval(liveInterval);
                liveInterval = null;
                btn.innerText = "▶️ فعال کردن پایش زنده";
            } else {
                liveInterval = setInterval(refreshScreen, 2000);
                btn.innerText = "⏸ متوقف کردن پایش زنده";
            }
        }

        function refreshStats() {
            fetch('/stats').then(res => res.json()).then(data => {
                document.getElementById('cpu_txt').innerText = data.cpu + '%';
                document.getElementById('cpu_bar').style.width = data.cpu + '%';
                document.getElementById('ram_txt').innerText = data.ram + '%';
                document.getElementById('ram_bar').style.width = data.ram + '%';
                
                let bat_status = data.battery_percent + '% ' + (data.power_plugged ? '[متصل به شارژر]' : '[در حال استفاده از باتری]');
                document.getElementById('bat_txt').innerText = bat_status;

                // اگر شارژر قطع شد یا باتری خیلی کم بود کارت وضعیت قرمز می‌شود
                if (!data.power_plugged && data.battery_percent < 25) {
                    document.getElementById('statusCard').classList.add('alert-active');
                } else {
                    document.getElementById('statusCard').classList.remove('alert-active');
                }
            });
        }

        function sendCMD() {
            let cmd = document.getElementById('cmdInput').value;
            let outputDiv = document.getElementById('cmdOutput');
            outputDiv.innerText = "در حال اجرا روی لایه سیستم...";
            
            fetch('/terminal', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({command: cmd})
            }).then(res => res.json()).then(data => {
                outputDiv.innerText = data.output;
            });
        }

        function sendTTS() {
            let text = document.getElementById('ttsInput').value;
            fetch('/tts', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({text: text})
            }).then(res => res.json()).then(data => alert("پیام ارسال شد"));
        }

        function openURL() {
            let url = document.getElementById('urlInput').value;
            fetch('/open-url', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({url: url})
            }).then(res => res.json()).then(data => alert("لینک باز شد"));
        }

        function runAction(route) {
            fetch(route).then(res => res.json()).then(data => {
                if(data.status) alert(data.status);
            });
        }
    </script>
</body>
</html>
"""

LOGIN_TEMPLATE = """
<!DOCTYPE html>
<html lang="fa">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Matrix - Core Verification</title>
    <style>
        body { background-color: #030712; color: #00ffcc; font-family: monospace; text-align: center; padding-top: 120px; direction: rtl; }
        .login-box { display: inline-block; background: #0b1329; padding: 35px; border: 1px solid #00ffcc; border-radius: 8px; box-shadow: 0 0 25px #00ffcc44; }
        input { display: block; width: 220px; margin: 12px auto; padding: 12px; background: #070d1e; border: 1px solid #00ffcc; color: white; border-radius: 4px; text-align: center; font-size: 14px;}
        .btn { padding: 12px 25px; background: transparent; border: 1px solid #00ffcc; color: #00ffcc; cursor: pointer; font-weight: bold; font-size: 14px;}
        .btn:hover { background: #00ffcc; color: #030712; box-shadow: 0 0 15px #00ffcc; }
    </style>
</head>
<body>
    <div class="login-box">
        <h2>🔒 ورود به پروتکل ماتریس ۴.۰</h2>
        <form method="POST" action="/login">
            <input type="text" name="username" placeholder="کد کاربری" required>
            <input type="password" name="password" placeholder="کد عبور امنیتی" required>
            <button type="submit" class="btn">تایید هویت سیستم</button>
        </form>
    </div>
</body>
</html>
"""

def is_logged_in():
    return session.get('logged_in') == True

@app.route('/')
def index():
    if not is_logged_in():
        return render_template_string(LOGIN_TEMPLATE)
    return render_template_string(HTML_TEMPLATE)

@app.route('/login', methods=['POST'])
def login():
    if request.form.get('username') == ADMIN_USERNAME and request.form.get('password') == ADMIN_PASSWORD:
        session['logged_in'] = True
        return redirect(url_for('index'))
    return "❌ دسترسی غیرمجاز! لایه امنیتی مانع ورود شما شد."

@app.route('/screen.live')
def live_screen():
    if not is_logged_in(): return "Access Denied", 403
    screenshot = pyautogui.screenshot()
    frame = np.array(screenshot)
    frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
    # فشرده سازی فوق العاده فریم‌ها برای لود سریع در بستر اینترنت خارج از خانه
    _, buffer = cv2.imencode('.jpg', frame, [cv2.IMWRITE_JPEG_QUALITY, 40])
    return send_file(io.BytesIO(buffer), mimetype='image/jpeg')

@app.route('/stats')
def stats():
    if not is_logged_in(): return jsonify({"error": "Unauthorized"}), 403
    battery = psutil.sensors_battery()
    return jsonify({
        "cpu": psutil.cpu_percent(),
        "ram": psutil.virtual_memory().percent,
        "battery_percent": battery.percent if battery else 100,
        "power_plugged": battery.power_plugged if battery else True
    })

@app.route('/terminal', methods=['POST'])
def terminal():
    if not is_logged_in(): return jsonify({"error": "Unauthorized"}), 403
    command = request.get_json().get('command', '')
    try:
        output = subprocess.check_output(command, shell=True, stderr=subprocess.STDOUT, text=True, timeout=8)
    except Exception as e:
        output = str(e)
    return jsonify({"output": output})

@app.route('/tts', methods=['POST'])
def tts_engine():
    if not is_logged_in(): return jsonify({"error": "Unauthorized"}), 403
    text = request.get_json().get('text', '')
    speak_text(text)
    return jsonify({"status": "Done"})

@app.route('/open-url', methods=['POST'])
def open_url():
    if not is_logged_in(): return jsonify({"error": "Unauthorized"}), 403
    url = request.get_json().get('url', '')
    webbrowser.open(url)
    return jsonify({"status": "URL Opened"})

@app.route('/media/<action>')
def media_control(action):
    if not is_logged_in(): return "Unauthorized", 403
    if action == "volumeup": pyautogui.press("volumeup")
    elif action == "volumedown": pyautogui.press("volumedown")
    elif action == "mute": pyautogui.press("volumemute")
    return jsonify({"success": True})

@app.route('/lock')
def lock_pc():
    if not is_logged_in(): return "Unauthorized", 403
    if platform.system() == "Windows":
        os.system("rundll32.exe user32.dll,LockWorkStation")
    return jsonify({"status": "سیستم با موفقیت لاک شد."})

@app.route('/shutdown')
def shutdown():
    if not is_logged_in(): return "Unauthorized", 403
    if platform.system() == "Windows":
        os.system("shutdown /s /t 1")
    return jsonify({"status": "دستور خاموشی مطلق اجرا شد."})

if __name__ == '__main__':
    # اجرای وب‌اپلیکیشن روی پورت محلی ۵۰۰۰
    app.run(host='0.0.0.0', port=5000, debug=False)