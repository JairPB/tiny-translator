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
        status_label.config(text="Translating...")
        window.update()
        try:
            translated_text = asyncio.run(
                translate_text(text, target_language))
            text_output.config(state="normal")
            text_output.delete("1.0", tk.END)
            text_output.insert(tk.END, translated_text.text)
            text_output.config(state="disabled")
            status_label.config(text="Translation complete!")
        except Exception as e:
            status_label.config(text=f"Error: {str(e)}")
    else:
        status_label.config(text="Please enter text to translate.")


window = tk.Tk()
window.title("Fancy Translator")
window.geometry("500x400")
window.configure(bg='#e6f7ff')
window.resizable(True, True)

# Title label
title_label = tk.Label(window, text="Language Translator", font=(
    'Arial', 16, 'bold'), bg='#e6f7ff', fg='#003366')
title_label.grid(row=0, column=0, columnspan=2, pady=10)

# Input label
input_label = tk.Label(window, text="Enter text to translate:", font=(
    'Arial', 12), bg='#e6f7ff', fg='#003366')
input_label.grid(row=1, column=0, sticky='w', padx=10)

# Text input
text_input = tk.Text(window, height=5, width=50, font=('Arial', 10))
text_input.grid(row=2, column=0, columnspan=2, padx=10, pady=5)

# Language selector label
lang_label = tk.Label(window, text="Target language:",
                      font=('Arial', 12), bg='#e6f7ff', fg='#003366')
lang_label.grid(row=3, column=0, sticky='w', padx=10)

# Language selector
language_var = tk.StringVar(window)
language_var.set("en")  # default value

# Language menu with more options
languages = {
    "en": "English",
    "es": "Spanish",
    "fr": "French",
    "de": "German",
    "ja": "Japanese",
    "it": "Italian",
    "pt": "Portuguese",
    "zh-cn": "Chinese (Simplified)",
    "ru": "Russian",
    "ar": "Arabic"
}
language_menu = tk.OptionMenu(window, language_var, *languages.keys())
language_menu.config(font=('Arial', 10), bg='#cce7ff')
language_menu.grid(row=3, column=1, sticky='w', padx=10)

# Translate button
translate_button = tk.Button(window, text="Translate", command=translate, font=(
    'Arial', 12, 'bold'), bg='#007acc', fg='white', activebackground='#005999')
translate_button.grid(row=4, column=0, columnspan=2, pady=10)

# Output label
output_label = tk.Label(window, text="Translated text:", font=(
    'Arial', 12), bg='#e6f7ff', fg='#003366')
output_label.grid(row=5, column=0, sticky='w', padx=10)

# Text output
text_output = tk.Text(window, height=5, width=50,
                      state="disabled", font=('Arial', 10))
text_output.grid(row=6, column=0, columnspan=2, padx=10, pady=5)

# Status label
status_label = tk.Label(window, text="", font=(
    'Arial', 10), bg='#e6f7ff', fg='red')
status_label.grid(row=7, column=0, columnspan=2, pady=5)

# Configure grid weights for resizing
window.columnconfigure(0, weight=1)
window.columnconfigure(1, weight=1)
window.rowconfigure(2, weight=1)
window.rowconfigure(6, weight=1)

if __name__ == "__main__":
    window.mainloop()
