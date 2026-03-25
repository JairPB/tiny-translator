import asyncio
import tkinter as tk
from googletrans import Translator


async def translate_text(text, target_language):
    async with Translator() as translator:
        result = await translator.translate(text, dest=target_language)
        return result


def translate():
    text = text_input.get("1.0", tk.END).strip()
    target_language = language_var.get()

    if text:
        translated_text = asyncio.run(translate_text(text, target_language))
        text_output.config(state="normal")
        text_output.delete("1.0", tk.END)
        text_output.insert(tk.END, translated_text.text)
        text_output.config(state="disabled")


window = tk.Tk()
window.title("Translator")
window.geometry("400x300")

# Text input
text_input = tk.Text(window, height=5, width=40)
text_input.pack(pady=10)

# Language selector
language_var = tk.StringVar(window)
language_var.set("en")  # default value

# Language menu
language_menu = tk.OptionMenu(
    window, language_var, "en", "es", "fr", "de", "ja")
language_menu.pack()

# Translate button
translate_button = tk.Button(window, text="Translate", command=translate)
translate_button.pack(pady=10)

# Text output
text_output = tk.Text(window, height=5, width=40, state="disabled")
text_output.pack(pady=10)

if __name__ == "__main__":
    window.mainloop()
