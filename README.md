🖥️ Python Reverse Shell

A simple reverse shell written in Python for educational and ethical hacking purposes.

⚠️ Disclaimer: This project is for authorized testing, training, and learning only.
Using it on systems without permission is illegal.

✨ Features

Simple TCP reverse shell communication

Interactive remote command execution

Multi-threaded server (send & receive simultaneously)

Easy to read and modify

📂 Files
```bash
  server.py   # The command & control server
  client.py   # The reverse shell client
```
⚙️ Configuration

In both files, you can edit:

server_ip → Server IP address

server_port → Default 7777

HEADER → Buffer size (default 1024)

FORMAT → Encoding (utf-8)

💡 Tip: If client and server are on different networks, use the server’s public IP or configure port forwarding.

🚀 How to Use
1️⃣ Start the server
```bash
  python3 server.py
```

Example output:

[LISTENING] Server running on 192.168.x.x:7777

2️⃣ Run the client
```bash
  python3 client.py
```
3️⃣ Send commands

Type commands in the server console.
Example:
```bash
$ whoami
victim-user
```
4️⃣ Exit

Type:
```bash
exit(0)
```

to close the connection.

🛠 How It Works

Server:

Waits for client connection.

Sends commands to client.

Receives and prints client’s output.

Client:

Connects to the server.

Waits for commands.

Executes commands using subprocess and sends back the output.

🔐 Security Tips

Use only in a controlled lab environment.

Add authentication before executing commands.

Use TLS encryption for secure communication.

Log all activity for audits.

📜 License

MIT License — use responsibly.
