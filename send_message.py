import subprocess

def send_message(to, text):
    script = f'tell application "Messages" to send "{text}" to buddy "{to}"'
    subprocess.run(['osascript', '-e', script])

send_message("+14087611353", "hello from python")