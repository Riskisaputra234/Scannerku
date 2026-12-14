import socket
target = input("Mau ngecek rumah siapa? : ")
print("Lagi ngecek:", target)
for port in [80, 443, 22, 8080]:
    s = socket.socket()
    s.settimeout(5)
    hasil = s.connect_ex((target, port))
    if hasil == 0:
        print(f"Port {port} : KEBUKA!")
    else:
        print(f"Port {port} : KETUTUP")
    s.close()
print("Selesai bos!")
