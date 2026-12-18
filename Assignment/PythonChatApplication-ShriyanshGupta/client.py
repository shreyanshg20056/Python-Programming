import socket
import threading
import queue
import tkinter as tk
from layout import ChatLayout

HOST = "127.0.0.1"
PORT = 5000


class ChatClient:

    def __init__(self, root):
        self.root = root
        self.gui = ChatLayout(root, "Client")

        self.client = None
        self.messages = queue.Queue()

        self.gui.send_button.config(
            command=self.send_message
        )

        self.gui.add_message("Connecting to server...")

        threading.Thread(
            target=self.connect_server, daemon=True
        ).start()

        self.root.after(100, self.process_messages)

    def connect_server(self):
        try:
            self.client = socket.socket(
                socket.AF_INET, socket.SOCK_STREAM
            )

            self.client.connect((HOST, PORT))

            self.messages.put("Connected to server!")

            threading.Thread(
                target=self.receive_messages, daemon=True
            ).start()

        except OSError as e:
            self.messages.put(f"Connection failed: {e}")

    def receive_messages(self):
        buffer = ""

        try:
            while True:
                data = self.client.recv(1024)

                if not data:
                    break

                buffer += data.decode("utf-8")

                while "\n" in buffer:
                    message, buffer = buffer.split("\n", 1)
                    self.messages.put("Server: " + message)

        except OSError:
            pass

        self.messages.put("Server disconnected.")

    def send_message(self):
        message = self.gui.entry.get().strip()

        if message and self.client:
            try:
                self.client.sendall(
                    (message + "\n").encode("utf-8")
                )

                self.gui.add_message("Client: " + message)
                self.gui.entry.delete(0, tk.END)

            except OSError:
                self.gui.add_message("Unable to send message.")

    def process_messages(self):
        while not self.messages.empty():
            self.gui.add_message(self.messages.get())

        self.root.after(100, self.process_messages)