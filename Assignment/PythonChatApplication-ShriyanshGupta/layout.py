import tkinter as tk
from tkinter import scrolledtext


class ChatLayout:

    def __init__(self, root, title):
        self.root = root
        self.root.title(title)
        self.root.geometry("400x450")

        self.chat_area = scrolledtext.ScrolledText(
            root, state="disabled", height=18
        )
        self.chat_area.pack(
            padx=10, pady=10, fill="both", expand=True
        )

        self.entry = tk.Entry(root)
        self.entry.pack(padx=10, pady=5, fill="x")

        self.send_button = tk.Button(
            root, text="Send"
        )
        self.send_button.pack(pady=5)

    def add_message(self, message):
        self.chat_area.config(state="normal")
        self.chat_area.insert(tk.END, message + "\n")
        self.chat_area.config(state="disabled")
        self.chat_area.see(tk.END)