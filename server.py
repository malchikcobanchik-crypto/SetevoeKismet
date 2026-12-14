import socket
import os
import time
import winsound
import ctypes  

def handle_command(cmd):
    cmd = cmd.strip().upper()
    if cmd == 'CALC':
        os.system('start calc') 
        return 'OK'
    elif cmd == 'UPTIME':
        return f'OK Uptime: {int(time.time())}s' 
    elif cmd == 'BEEP':
        print('\a', end='', flush=True) 
        return 'OK BEEP SENT'
    elif cmd == 'SCREEN_OFF':
        os.system('powershell -c "(Add-Type \'[DllImport(\\"user32.dll\\")] public static extern int SendMessage(int a, int b, int c, int d)\' -Name W -Pas)::SendMessage(-1,274,61808,2)"')
        return 'OK SCREEN OFF'
    return 'ERROR: Unknown Command'

def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind(('127.0.0.1', 5000))
    server.listen(1)
    print("[SERVER] Запущен на порту 5000. Жду клиента...")
    
    conn, addr = server.accept()
    print(f"[SERVER] Клиент подключен: {addr}")
    
    while True:
        try:
            data = conn.recv(1024).decode('utf-8')
            if not data:
                break
            print(f"[SERVER] Получена команда: {data}")
            response = handle_command(data)
            conn.send(response.encode('utf-8'))
        except ConnectionResetError:
            print("[SERVER] Клиент отключился.")
            break
            
    conn.close()
    server.close()

if __name__ == "__main__":
    start_server()