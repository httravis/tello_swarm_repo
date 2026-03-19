import socket, time

SSID = "Tello_Swarm"
PASS = "CYSECyRangeNAS"

TELLO_IP = "192.168.10.1"
TELLO_PORT = 8889

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind(("", 9000))

def send(cmd):
    print("Sending:", cmd)
    sock.sendto(cmd.encode(), (TELLO_IP, TELLO_PORT))
    try:
        data, _ = sock.recfrom(1024)
        print("Response:", data.decode())
    except:
        print("No response")
    time.sleep(1)

send("command")
send(f"ap {SSID} {PASS}")

print("Sent. Drone should reboot and join the router.")