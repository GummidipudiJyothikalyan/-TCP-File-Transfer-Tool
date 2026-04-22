import socket
import os

HOST = '0.0.0.0'
PORT = 5001
BUFFER = 4096
SAVE_DIR = "received_files"

os.makedirs(SAVE_DIR, exist_ok=True)

print("=" * 40)
print("   TCP File Transfer - SERVER")
print("=" * 40)

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind((HOST, PORT))
    s.listen(1)
    print(f"[*] Listening on port {PORT}...")
    print(f"[*] Files will be saved to: {SAVE_DIR}/")

    while True:
        conn, addr = s.accept()
        with conn:
            print(f"\n[+] Connected from {addr}")

            # Receive filename and filesize (format: "filename|filesize")
            header = conn.recv(1024).decode()
            filename, filesize = header.split("|")
            filesize = int(filesize)
            save_path = os.path.join(SAVE_DIR, filename)

            print(f"[*] Receiving: {filename} ({filesize} bytes)")

            received = 0
            with open(save_path, 'wb') as f:
                while received < filesize:
                    chunk = conn.recv(min(BUFFER, filesize - received))
                    if not chunk:
                        break
                    f.write(chunk)
                    received += len(chunk)

                    # Progress
                    percent = (received / filesize) * 100
                    print(f"\r[+] Progress: {percent:.1f}% ({received}/{filesize} bytes)", end="")

            print(f"\n[✓] File saved to: {save_path}")
            print("[*] Waiting for next connection...")
