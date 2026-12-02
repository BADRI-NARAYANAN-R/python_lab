import socket
import tkinter as tk

client = None

# Connect to Server
def connect():
    global client

    try:
        client = socket.socket()
        client.setblocking(False)

        try:
            client.connect(("127.0.0.1", 5000))
        except BlockingIOError:
            pass

        root.after(100, check_connection)

    except OSError:
        status.config(text="Connection Failed", fg="red")


# Check Connection
def check_connection():
    import select

    if client is None:
        return

    try:
        ready = select.select([], [client], [], 0)[1]

        if ready:
            error = client.getsockopt(socket.SOL_SOCKET,
                                      socket.SO_ERROR)

            if error == 0:
                status.config(text="Connected to Server",fg="green")
                receive()
            else:
                status.config(text="Connection Failed",fg="red")
    except OSError:
        status.config(text="Connection Failed", fg="red")


# Receive Message
def receive():
    try:
        msg = client.recv(1024).decode()

        if msg:
            chat.insert(tk.END, "Server: " + msg + "\n")
        else:
            status.config(text="Server Disconnected", fg="red")
            return

    except BlockingIOError:
        pass
    except OSError:
        status.config(text="Server Disconnected", fg="red")
        return

    root.after(100, receive)


# Send Message
def send():
    msg = entry.get()

    if msg:
        try:
            client.sendall(msg.encode())
            chat.insert(tk.END, "You: " + msg + "\n")
            entry.delete(0, tk.END)
        except OSError:
            status.config(text="Server Disconnected", fg="red")

# Exit
def exit_app():
    try:
        if client:
            client.close()
    except:
        pass

    root.destroy()

# GUI
root = tk.Tk()
root.title("TCP Client")
root.geometry("450x450")
root.resizable(False, False)
root.config(bg="#EAF2F8")

tk.Label(root, text="TCP CLIENT",
         font=("Arial", 22, "bold"),
         bg="#EAF2F8", fg="#172554").pack(pady=15)

status = tk.Label(root, text="Connecting...",
                  font=("Arial", 11),
                  bg="#EAF2F8", fg="orange")
status.pack()

chat = tk.Text(root, width=48, height=15,
               font=("Arial", 10))
chat.pack(padx=15, pady=15)

entry = tk.Entry(root, width=40, font=("Arial", 12))
entry.pack(pady=5)

# Buttons
btn_frame = tk.Frame(root, bg="#EAF2F8")
btn_frame.pack(pady=15)

tk.Button(btn_frame, text="Send", width=12,bg="green", fg="white",command=send).grid(row=0, column=0, padx=10)

tk.Button(btn_frame, text="Exit", width=12,bg="red", fg="white",command=exit_app).grid(row=0, column=1, padx=10)

root.after(500, connect)
root.mainloop()
