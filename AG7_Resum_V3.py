import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext, Label, Frame
import spacy
from spacy.lang.fr.stop_words import STOP_WORDS
import time

nlp = spacy.load('fr_core_news_sm')

couleur = {
    'ciel': '#00a8ff',
    'purple': '#800080',
    'white': '#FFFFFF',
    'black': '#000000',
    'red': '#FF5733',
    'backg': '#FAFAFA',
    'vert': '#037300',
}

def load_file():
    file_path = filedialog.askopenfilename()
    if file_path:
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                texte_entree.delete(1.0, tk.END)
                texte_entree.insert(tk.END, file.read())
        except Exception as e:
            messagebox.showerror("AG7 Resum Erreur", f"Impossible de charger le fichier : {e}")

def summarize():
    text = texte_entree.get(1.0, tk.END).strip()
    if not text:
        messagebox.showwarning("AG7 Resum Avertissement", "Veuillez entrer du texte à résumer.")
        return

    messagebox.showinfo("AG7 Resum Message", "Attendez un moment")
    time.sleep(3)

    doc = nlp(text)
    word_frequencies = {}
    for word in doc:
        if word.text.lower() not in STOP_WORDS and word.is_alpha:
            word_frequencies[word.text.lower()] = word_frequencies.get(word.text.lower(), 0) + 1

    max_frequency = max(word_frequencies.values(), default=1)
    for word in word_frequencies:
        word_frequencies[word] /= max_frequency

    sentence_scores = {}
    for sentence in doc.sents:
        for word in sentence:
            if word.text.lower() in word_frequencies:
                sentence_scores[sentence] = sentence_scores.get(sentence, 0) + word_frequencies[word.text.lower()]

    summary_sentences = sorted(sentence_scores, key=sentence_scores.get, reverse=True)[:5]
    summary = '\n'.join([str(sentence) for sentence in summary_sentences if len(str(sentence)) > 20])
    
    texte_sortie.delete(1.0, tk.END)
    texte_sortie.insert(tk.END, summary)

def clear_text():
    texte_entree.delete(1.0, tk.END)
    texte_sortie.delete(1.0, tk.END)

fenetre = tk.Tk()
fenetre.title("AG7 Resum")
fenetre.geometry('900x650')
fenetre.config(bg=couleur['backg'])
fenetre.resizable(False, False)

frame_top = Frame(fenetre, width=900, height=70, bg=couleur['black'], bd=0)
frame_top.place(x=0, y=0)
txt_titre = Label(fenetre, text="AG7 RESUME", font=("Chiller", 18, "bold"), fg=couleur['white'], bg=couleur['black'])
txt_titre.place(x=20, y=20)

texte_entree = scrolledtext.ScrolledText(fenetre, height=20, width=44, font="Arial 12")
texte_entree.insert(1.0, "Collez ici votre texte ou votre article")
texte_entree.place(x=12, y=150)
texte_sortie = scrolledtext.ScrolledText(fenetre, height=20, width=44, font="Arial 12")
texte_sortie.place(x=453, y=150)

fenetre.bind('<Control-v>', lambda event: texte_entree.event_generate('<<Paste>>'))

tk.Button(fenetre, text="Charger", command=load_file, bg=couleur['white'], fg=couleur['black']).place(x=20, y=120)
tk.Button(fenetre, text="Coller", bg=couleur['ciel'], fg=couleur['white'], command=lambda:texte_entree.event_generate('<<Paste>>')).place(x=90, y=120)
tk.Button(fenetre, text="Résumer", command=summarize, bg=couleur['vert'], fg=couleur['white']).place(x=150, y=120)
tk.Button(fenetre, text="Vider", command=clear_text, bg=couleur['red'], fg=couleur['white']).place(x=230, y=120)
tk.Button(fenetre, text="Copier", command=lambda: fenetre.clipboard_append(texte_sortie.get("1.0","end-1c")), bg=couleur['white'], fg=couleur['black']).place(x=810, y=120)

fenetre.mainloop()
