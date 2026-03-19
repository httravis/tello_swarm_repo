import socket, time

SSID = "Tello_Swarm"
PASS = "CYSECyRangeNAS"

TELLO_IP = "192.168.10.1"
TELLO_PORT = 8889

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind(("", 9000))

def send(cmd):
    sock.sendto(cmd.encode(), (TELLO_IP, TELLO_PORT))
    time.sleep(0.7)

send("command")
send(f"ap {SSID} {PASS}")

print("Sent. Drone should reboot and join the router.")