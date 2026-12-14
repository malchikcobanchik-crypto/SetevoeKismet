import socket

def start_client():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        client.connect(('127.0.0.1', 5000))
        print("[CLIENT] Подключено к серверу.")
        print("Доступные команды: CALC, UPTIME, BEEP, SCREEN_OFF")
        
        while True:
            cmd = input("\n[CLIENT] Введи команду (или EXIT): ")
            if cmd.upper() == 'EXIT':
                break
            client.send(cmd.encode('utf-8'))
            response = client.recv(1024).decode('utf-8')
            print(f"[CLIENT] Ответ: {response}")
    except ConnectionRefusedError:
        print("[CLIENT] Ошибка: Сервер не запущен!")
    finally:
        client.close()

if __name__ == "__main__":
    start_client()