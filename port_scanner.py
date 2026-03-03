import socket
from datetime import datetime

def scan_port(ip, port, timeout=1.5):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(timeout)
    try:
        result = s.connect_ex((ip, port))
        if result == 0:
            return True
        return False
    except socket.error:
        return False
    finally:
        s.close()

def main():
    target = input("Nhap IP can quet (vd: 192.168.1.5): ").strip()
    start_port = int(input("Nhap port bat dau: "))
    end_port = int(input("Nhap port ket thuc: "))

    print("\n=== BAT DAU QUET ===")
    print(f"Target: {target}")
    print(f"Range : {start_port}-{end_port}")
    print("Time  :", datetime.now())
    print("---------------------------")

    open_ports = []

    for port in range(start_port, end_port + 1):
        if scan_port(target, port):
            print(f"[OPEN] {port}")
            open_ports.append(port)

    print("\n=== KET QUA ===")
    if open_ports:
        print("Cac port mo:", open_ports)
    else:
        print("Khong tim thay port mo trong khoang nay.")

if __name__ == "__main__":
    main()