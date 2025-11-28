# client2.py (Alıcı)
import socket
import zlib  

def calculate_checksum(data, method):
    if method == "CRC32":
        return hex(zlib.crc32(data.encode()) & 0xffffffff)[2:]
    return "0000"

HOST = '127.0.0.1'
PORT = 65433  # Client 2'nin dinleyeceği port

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((HOST, PORT))
    s.listen()
    print(f"Client 2 dinliyor: {PORT}...")
    
    conn, addr = s.accept()
    with conn:
        print(f"Bağlantı kabul edildi: {addr}")
        while True:
            packet = conn.recv(1024).decode()
            if not packet: break
            
            
            try:
                
                data, method, incoming_control = packet.split("|")
                
                
                computed_control = calculate_checksum(data, method)
                
                print(f"\n--- SONUÇ ---")
                print(f"Gelen Veri: {data}")
                print(f"Yöntem: {method}")
                print(f"Gelen Hash: {incoming_control}")
                print(f"Hesaplanan: {computed_control}")
                
                if incoming_control == computed_control:
                    print("Durum: VERI DOGRU (DATA CORRECT)")
                else:
                    print("Durum: VERI BOZUK (DATA CORRUPTED)")
            except ValueError:
                print("Hatalı paket formatı.")