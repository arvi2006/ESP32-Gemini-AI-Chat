import serial
import threading
import tkinter as tk

from tkinter import filedialog
from tkinter.scrolledtext import ScrolledText

PORT = "COM3"
BAUD = 115200

try:
    ser = serial.Serial(PORT, BAUD, timeout=1)
except serial.SerialException as e:
    print("Serial Error:", e)
    exit()

last_response = ""


def insert_markdown(text):
    global last_response

    last_response = text

    chat.configure(state="normal")

    chat.insert(tk.END, "🤖 AI:\n", "bot")

    lines = text.split("\n")

    for line in lines:

        line = line.rstrip()

        if line.strip() in ["---", "----", "-----"]:
            continue

        line = line.lstrip("#").strip()

        if line.startswith("* "):
            line = "• " + line[2:]

        line = line.replace("**", "")
        line = line.replace("*", "")

        chat.insert(tk.END, line + "\n", "bot")

    chat.insert(tk.END, "\n")

    chat.configure(state="disabled")
    chat.yview(tk.END)


def read_serial():

    message = ""
    collecting = False

    while True:

        try:

            line = ser.readline().decode(
                "utf-8",
                errors="ignore"
            ).strip()

            if not line:
                continue

            if "Answer:" in line:
                collecting = True
                message = ""
                continue

            if "Ask your question:" in line:

                if message.strip():

                    root.after(
                        0,
                        lambda msg=message:
                        insert_markdown(msg)
                    )

                collecting = False
                message = ""

                continue

            if collecting:
                message += line + "\n"

        except Exception:
            pass


def send(event=None):

    msg = entry.get().strip()

    if not msg:
        return

    chat.configure(state="normal")

    chat.insert(
        tk.END,
        f"🧑 You: {msg}\n\n",
        "user"
    )

    chat.configure(state="disabled")

    chat.yview(tk.END)

    try:
        ser.write((msg + "\n").encode())

    except Exception as e:
        print("Write Error:", e)

    entry.delete(0, tk.END)


def copy_last():

    root.clipboard_clear()
    root.clipboard_append(last_response)


def save_chat():

    text = chat.get("1.0", tk.END)

    file = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[
            ("Text Files", "*.txt")
        ]
    )

    if file:

        with open(
            file,
            "w",
            encoding="utf-8"
        ) as f:

            f.write(text)


def on_close():

    if ser.is_open:
        ser.close()

    root.destroy()


root = tk.Tk()

root.title("ESP32 Gemini Chat")
root.geometry("650x560")
root.configure(bg="#0f172a")

chat = ScrolledText(
    root,
    wrap=tk.WORD,
    font=("Segoe UI", 11),
    bg="#020617",
    fg="white",
    insertbackground="white"
)

chat.tag_config(
    "user",
    foreground="#38bdf8"
)

chat.tag_config(
    "bot",
    foreground="#22c55e"
)

chat.pack(
    expand=True,
    fill="both",
    padx=8,
    pady=8
)

chat.configure(state="disabled")

entry = tk.Entry(
    root,
    font=("Segoe UI", 12),
    bg="#697ED7",
    fg="white",
    insertbackground="white"
)

entry.pack(
    fill="x",
    padx=8,
    pady=5
)

entry.bind("<Return>", send)

btn_frame = tk.Frame(
    root,
    bg="#0f172a"
)

btn_frame.pack(fill="x")

send_btn = tk.Button(
    btn_frame,
    text="Send",
    command=send
)

copy_btn = tk.Button(
    btn_frame,
    text="Copy AI",
    command=copy_last
)

save_btn = tk.Button(
    btn_frame,
    text="Save Chat",
    command=save_chat
)

send_btn.pack(
    side="left",
    padx=5,
    pady=5
)

copy_btn.pack(
    side="left",
    padx=5
)

save_btn.pack(
    side="left",
    padx=5
)

threading.Thread(
    target=read_serial,
    daemon=True
).start()

root.protocol(
    "WM_DELETE_WINDOW",
    on_close
)

root.mainloop()
