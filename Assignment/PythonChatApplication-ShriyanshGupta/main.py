import tkinter as tk
import sys

from client import ChatClient
from server import ChatServer


def main():

    if len(sys.argv) != 2 or sys.argv[1] not in ("server", "client"):
        print("Usage:")
        print("python main.py server")
        print("python main.py client")
        return

    root = tk.Tk()

    if sys.argv[1] == "server":
        app = ChatServer(root)

    else:
        app = ChatClient(root)

    root.mainloop()


if __name__ == "__main__":
    main()