import socket
import random

def inject_error(data):
    method = random.choice(["bit_flip", "char_sub", "none"]) 
    
    if method == "none":
        return data
        
    data_list = list(data)
    if not data_list: return data
    
    if method == "char_sub": 
        idx = random.randint(0, len(data_list)-1)
        data_list[idx] = 'X' 
        print(f"[Server] Hata enjekte edildi: Karakter Değiştirme -> {idx}. index")

    elif method == "bit_flip": 
        idx = random.randint(0, len(data_list)-1)
        data_list[idx] = chr(ord(data_list[idx]) ^ 1) 
        print(f"[Server] Hata enjekte edildi: Bit Flip")

    return "".join(data_list)


HOST = '127.0.0.1'
LISTEN_PORT = 65432 # Client 1'i dinler
TARGET_PORT = 65433 # Client 2'ye gönderir


sender_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
try:
    sender_socket.connect((HOST, TARGET_PORT))
    print("Server, Client 2'ye bağlandı.")
except:
    print("Önce Client 2'yi başlatın!")
    exit()


with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((HOST, LISTEN_PORT))
    s.listen()
    print(f"Server, Client 1'i bekliyor: {LISTEN_PORT}...")
    
    conn, addr = s.accept()
    with conn:
        print(f"Client 1 bağlandı: {addr}")
        while True:
            packet = conn.recv(1024).decode()
            if not packet: break
            
            print(f"[Server] Gelen Paket: {packet}")
            
            
            try:
                data, method, ctrl = packet.split("|")
                corrupted_data = inject_error(data)
                
                
                new_packet = f"{corrupted_data}|{method}|{ctrl}"
                sender_socket.sendall(new_packet.encode())
                print(f"[Server] İletilen Paket: {new_packet}")
            except:
                pass