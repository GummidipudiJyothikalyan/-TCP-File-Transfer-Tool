import socket
import os

HOST = '127.0.0.1'  # Change this to server IP if on another machine
PORT = 5001
BUFFER = 4096

print("=" * 40)
print("   TCP File Transfer - CLIENT")
print("=" * 40)

filepath = input("[?] Enter the path of the file to send: ").strip()

if not os.path.exists(filepath):
    print("[!] File not found. Please check the path.")
    exit()

filename = os.path.basename(filepath)
filesize = os.path.getsize(filepath)

print(f"[*] Connecting to {HOST}:{PORT}...")

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    try:
        s.connect((HOST, PORT))
        print(f"[+] Connected to server!")

        # Send header: filename and filesize
        header = f"{filename}|{filesize}"
        s.send(header.encode())

        print(f"[*] Sending: {filename} ({filesize} bytes)")

        sent = 0
        with open(filepath, 'rb') as f:
            while chunk := f.read(BUFFER):
                s.sendall(chunk)
                sent += len(chunk)

                # Progress
                percent = (sent / filesize) * 100
                print(f"\r[+] Progress: {percent:.1f}% ({sent}/{filesize} bytes)", end="")

        print(f"\n[✓] File sent successfully!")

    except ConnectionRefusedError:
        print("[!] Could not connect. Is the server running?")
    except Exception as e:
        print(f"[!] Error: {e}")
