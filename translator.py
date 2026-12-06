import tkinter as tk
from tkinter import ttk, messagebox
from deep_translator import GoogleTranslator, MyMemoryTranslator

def translate_text():
    text = input_box.get("1.0", tk.END).strip()
    source = source_var.get()
    target = target_var.get()

    if not text:
        messagebox.showwarning("Warning", "Please enter some text!")
        return

    if source == target:
        output_box.delete("1.0", tk.END)
        output_box.insert(tk.END, text)
        return

    translate_button.config(state="disabled", text="Translating...")
    root.update_idletasks()

    try:
        try:
            translator = GoogleTranslator(source=source, target=target)
            result = translator.translate(text)
        except Exception:
            language_codes = {
                "en": "en-GB",
                "te": "te-IN",
                "hi": "hi-IN",
                "fr": "fr-FR",
                "es": "es-ES",
                "de": "de-DE"
            }

            translator = MyMemoryTranslator(
                source=language_codes[source],
                target=language_codes[target]
            )
            result = translator.translate(text)

        output_box.delete("1.0", tk.END)
        output_box.insert(tk.END, result)

    except Exception as e:
        messagebox.showerror("Translation Error", str(e))

    finally:
        translate_button.config(state="normal", text="Translate")


root = tk.Tk()
root.title("CodeAlpha Language Translator")
root.geometry("600x550")
root.configure(bg="#eef2ff")

heading = tk.Label(
    root,
    text="Language Translation Tool",
    font=("Arial", 22, "bold"),
    bg="#eef2ff",
    fg="#263a80"
)
heading.pack(pady=20)

tk.Label(root, text="Enter Your Text",
         font=("Arial", 12), bg="#eef2ff").pack()

input_box = tk.Text(root, height=6, width=60, font=("Arial", 11))
input_box.pack(pady=10)

languages = ["en", "te", "hi", "fr", "es", "de"]

source_var = tk.StringVar(value="en")
target_var = tk.StringVar(value="te")

tk.Label(root, text="Source Language",
         bg="#eef2ff").pack()

ttk.Combobox(
    root, textvariable=source_var,
    values=languages, state="readonly"
).pack(pady=7)

tk.Label(root, text="Target Language",
         bg="#eef2ff").pack()

ttk.Combobox(
    root, textvariable=target_var,
    values=languages, state="readonly"
).pack(pady=7)

translate_button = tk.Button(
    root, text="Translate",
    command=translate_text,
    bg="#263a80", fg="white",
    font=("Arial", 12, "bold"),
    width=18
)
translate_button.pack(pady=15)

tk.Label(root, text="Translated Text", bg="#eef2ff").pack()

output_box = tk.Text(root, height=6, width=60, font=("Arial", 11))
output_box.pack(pady=10)

root.mainloop()