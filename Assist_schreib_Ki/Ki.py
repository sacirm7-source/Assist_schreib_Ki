import tkinter as tk
from tkinter import scrolledtext
import ollama


def frage_qwen():
    frage = eingabe.get()

    if frage.strip() == "":
        return

    antwort_feld.insert(
        tk.END,
        "\nDu: " + frage + "\n"
    )

    antwort = ollama.chat(
        model="qwen2.5:3b",
        messages=[
            {
                "role": "user",
                "content": frage
            }
        ]
    )

    text = antwort["message"]["content"]

    antwort_feld.insert(
        tk.END,
        "Bot: " + text + "\n\n"
    )

    eingabe.delete(0, tk.END)


# Fenster erstellen
fenster = tk.Tk()
fenster.title("Assist Schreib KI")
fenster.geometry("800x600")


# Antwortbereich
antwort_feld = scrolledtext.ScrolledText(
    fenster,
    wrap=tk.WORD,
    width=90,
    height=30
)

antwort_feld.pack(
    padx=10,
    pady=10
)


# Eingabefeld
eingabe = tk.Entry(
    fenster,
    width=80
)

eingabe.pack(
    padx=10,
    pady=5
)


# Button
button = tk.Button(
    fenster,
    text="Frage an Bot",
    command=frage_qwen
)

button.pack(
    pady=5
)


fenster.mainloop()