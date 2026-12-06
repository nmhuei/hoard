import socket
import time

def send_and_recv(s, data):
    s.sendall(data)
    time.sleep(0.3)
    try:
        return s.recv(4096).decode('latin1', errors='replace')
    except Exception as e:
        return f"Error: {e}"

def test():
    s = socket.socket()
    s.settimeout(3)
    s.connect(('172.31.102.101', 10132))
    print(s.recv(4096).decode('latin1', errors='replace'))

    print("--- Test ping response ---")
    print(send_and_recv(s, b'ping\n'))
    print(send_and_recv(s, b'hello diagnostic\n'))

    print("--- Test config response ---")
    print(send_and_recv(s, b'config\n'))

    s.close()

if __name__ == '__main__':
    test()
