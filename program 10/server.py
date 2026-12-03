
import socket
import threading
import tkinter as tk
from tkinter import scrolledtext

# Server socket
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.bind(("127.0.0.1", 5000))
s.listen(1)

client = None

def receive():
    global client
    client, address = s.accept()
    chat.insert(tk.END, "Client connected!\n")

    while True:
        try:
            msg = client.recv(1024).decode()
            if not msg:
                break
            chat.insert(tk.END, "Client: " + msg + "\n")
        except:
            break

def send():
    msg = entry.get()
    if msg and client:
        chat.insert(tk.END, "You: " + msg + "\n")
        client.send(msg.encode())
        entry.delete(0, tk.END)

def exit_chat():
    try:
        if client:
            client.close()
        s.close()
    except:
        pass
    root.destroy()

# GUI
root = tk.Tk()
root.title("TCP Chat - Server")
root.geometry("400x500")

chat = scrolledtext.ScrolledText(root)
chat.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

entry = tk.Entry(root)
entry.pack(padx=10, pady=5, fill=tk.X)

# Button frame
button_frame = tk.Frame(root)
button_frame.pack(pady=5)

# Send button
tk.Button(button_frame, text="Send",
          command=send, bg="green",
          fg="white", width=12).pack(side=tk.LEFT, padx=5)

# Exit button
tk.Button(button_frame, text="Exit",
          command=exit_chat, bg="red",
          fg="white", width=12).pack(side=tk.LEFT, padx=5)

threading.Thread(target=receive, daemon=True).start()

root.mainloop()
