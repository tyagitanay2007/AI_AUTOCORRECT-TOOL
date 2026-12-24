import tkinter as tk
from spellchecker import SpellChecker
spell = SpellChecker()

def autocorrect():
    text = entry.get("1.0", tk.END).strip()
    corrected = []

    for word in text.split():
        if word.lower() in spell:
            corrected.append(word)
        else:
            suggestion = spell.correction(word)
            corrected.append(suggestion or word)

    result.delete("1.0", tk.END)
    result.insert(tk.END, " ".join(corrected))

window = tk.Tk()
window.title("AI Autocorrect Tool")
window.geometry("600x450")
window.configure(bg="#e8f0fe")

tk.Label(
    window, text="AI AUTOCORRECT TOOL",
    font=("Arial", 22, "bold"), bg="#e8f0fe"
).pack(pady=20)

tk.Label(window, text="Enter your text:", bg="#e8f0fe").pack()

entry = tk.Text(window, height=4, width=55)
entry.pack(pady=10)

tk.Button(
    window, text="Correct Spelling",
    command=autocorrect,
    bg="#2563eb", fg="white",
    font=("Arial", 12, "bold")
).pack(pady=10)

tk.Label(window, text="Corrected text:", bg="#e8f0fe").pack()

result = tk.Text(window, height=4, width=55)
result.pack(pady=10)

window.mainloop()