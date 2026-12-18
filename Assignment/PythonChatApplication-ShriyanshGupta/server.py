import socket
import threading
import queue
import tkinter as tk
from layout import ChatLayout

HOST = "127.0.0.1"
PORT = 5000


class ChatServer:

    def __init__(self, root):
        self.root = root
        self.gui = ChatLayout(root, "Server")

        self.conn = None
        self.messages = queue.Queue()

        self.gui.send_button.config(
            command=self.send_message
        )

        self.gui.add_message(
            "Server started. Waiting for client..."
        )

        threading.Thread(
            target=self.start_server, daemon=True
        ).start()

        self.root.after(100, self.process_messages)

    def start_server(self):
        server = socket.socket(
            socket.AF_INET, socket.SOCK_STREAM
        )

        server.setsockopt(
            socket.SOL_SOCKET, socket.SO_REUSEADDR, 1
        )

        try:
            server.bind((HOST, PORT))
            server.listen(1)

            self.messages.put("Server listening on port 5000...")

            self.conn, address = server.accept()

            self.messages.put(f"Client connected: {address}")

            threading.Thread(
                target=self.receive_messages, daemon=True
            ).start()

        except OSError as e:
            self.messages.put(f"Server error: {e}")

    def receive_messages(self):
        buffer = ""

        try:
            while True:
                data = self.conn.recv(1024)

                if not data:
                    break

                buffer += data.decode("utf-8")

                while "\n" in buffer:
                    message, buffer = buffer.split("\n", 1)
                    self.messages.put("Client: " + message)

        except OSError:
            pass

        self.messages.put("Client disconnected.")

    def send_message(self):
        message = self.gui.entry.get().strip()

        if message and self.conn:
            try:
                self.conn.sendall(
                    (message + "\n").encode("utf-8")
                )

                self.gui.add_message("Server: " + message)
                self.gui.entry.delete(0, tk.END)

            except OSError:
                self.gui.add_message("Unable to send message.")

    def process_messages(self):
        while not self.messages.empty():
            self.gui.add_message(self.messages.get())

        self.root.after(100, self.process_messages)