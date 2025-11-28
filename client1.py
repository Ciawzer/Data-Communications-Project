import socket
import zlib

def generate_checksum(data, method):
    if method == "CRC32":
        return hex(zlib.crc32(data.encode()) & 0xffffffff)[2:]
    elif method == "Parity":
        binary_data = ''.join(format(ord(i), '08b') for i in data)
        ones = binary_data.count('1')
        return "1" if ones % 2 != 0 else "0"
    return "0000"

HOST = '127.0.0.1'
PORT = 65432 

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((HOST, PORT))
    
    while True:
        text = input("Gönderilecek Metin (Çıkış için 'exit'): ")
        if text == 'exit': break
        
        method = "CRC32" 
        
        checksum = generate_checksum(text, method)
        
        
        packet = f"{text}|{method}|{checksum}"
        
        s.sendall(packet.encode())
        print(f"Gönderildi: {packet}")