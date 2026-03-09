import threading
import datetime
import os
import time
from flask import Flask, render_template
from flask_socketio import SocketIO
from playwright.sync_api import sync_playwright

app = Flask(__name__)
socketio = SocketIO(app, cors_allowed_origins="*")

def start_browser(meet_url):
    with sync_playwright() as p:
        user_data_dir = os.path.join(os.getcwd(), "user_data")
        context = p.chromium.launch_persistent_context(
            user_data_dir,
            headless=False,
            args=["--disable-blink-features=AutomationControlled"],
            permissions=['microphone', 'camera']
        )
        
        page = context.new_page()
        page.goto(meet_url)

        last_confirmed_text = ""
        current_pending_text = ""
        last_change_time = 0

        while True:
            try:
                speaker_el = page.locator('span.NWpY1d').last
                text_el = page.locator('div.ygicle').last

                if speaker_el.is_visible() and text_el.is_visible():
                    speaker = speaker_el.inner_text().strip()
                    new_text = text_el.inner_text().strip()

                    # If the text is changing, update the timer
                    if new_text != current_pending_text:
                        current_pending_text = new_text
                        last_change_time = time.time()
                    
                    # If 0.6 seconds have passed since the last change AND it's new
                    if (time.time() - last_change_time) > 0.35:
                        if current_pending_text != last_confirmed_text and current_pending_text != "":
                            socketio.emit('new_caption', {
                                'speaker': speaker,
                                'text': current_pending_text,
                                'time': datetime.datetime.now().strftime('%H:%M:%S')
                            })
                            last_confirmed_text = current_pending_text
                            print(f"[Confirmed] {speaker}: {current_pending_text}")

                page.wait_for_timeout(100) # Fast internal check
            except Exception:
                continue

@app.route('/')
def index(): return render_template('index.html')

@socketio.on('start_tracking')
def handle_start(data):
    threading.Thread(target=start_browser, args=(data['url'],), daemon=True).start()

if __name__ == '__main__':
    socketio.run(app, port=5000)