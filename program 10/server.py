import socket
import tkinter as tk

conn = None

# Start Server
def start_server():
    global server, conn

    server = socket.socket()
    server.bind(("127.0.0.1", 5000))
    server.listen(1)
    server.setblocking(False)

    status.config(text="Waiting for Client...")
    root.after(100, accept_client)


# Accept Client
def accept_client():
    global conn

    try_connection = server.accept() if False else None

    import select
    if select.select([server], [], [], 0)[0]:
        conn, addr = server.accept()
        conn.setblocking(False)
        status.config(text="Client Connected")
        receive()
    else:
        root.after(100, accept_client)


# Receive Message
def receive():
    import select

    if select.select([conn], [], [], 0)[0]:
        msg = conn.recv(1024).decode()

        if msg:
            chat.insert(tk.END, "Client: " + msg + "\n")
        else:
            status.config(text="Client Disconnected")
            conn.close()
            return

    root.after(100, receive)


# Send Message
def send():
    msg = entry.get()

    if msg and conn:
        conn.sendall(msg.encode())
        chat.insert(tk.END, "You: " + msg + "\n")
        entry.delete(0, tk.END)

# Exit
def exit_app():
    if conn:
        conn.close()

    server.close()
    root.destroy()

# GUI
root = tk.Tk()
root.title("TCP Server")
root.geometry("450x450")
root.resizable(False, False)
root.config(bg="#EAF2F8")

tk.Label(root, text="TCP SERVER",font=("Arial", 22, "bold"),bg="#EAF2F8", fg="#172554").pack(pady=15)

status = tk.Label(root, text="Starting Server...",font=("Arial", 11),bg="#EAF2F8", fg="green")
status.pack()

chat = tk.Text(root, width=48, height=15)
chat.pack(padx=15, pady=15)

entry = tk.Entry(root, width=40, font=("Arial", 12))
entry.pack(pady=5)

btn_frame = tk.Frame(root, bg="#EAF2F8")
btn_frame.pack(pady=15)

tk.Button(btn_frame, text="Send", width=12,bg="green", fg="white",command=send).grid(row=0, column=0, padx=10)

tk.Button(btn_frame, text="Exit", width=12,bg="red", fg="white",command=exit_app).grid(row=0, column=1, padx=10)

root.after(200, start_server)
root.mainloop()
