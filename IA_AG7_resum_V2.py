import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
import spacy
from spacy.lang.fr.stop_words import STOP_WORDS

try:
    nlp = spacy.load('fr_core_news_sm')
except OSError:
    messagebox.showerror("AG7 Resum Erreur", "Le modèle spaCy 'fr_core_news_sm' n'est pas installé.\nInstallez-le avec : python -m spacy download fr_core_news_sm")
    exit(1)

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

    # Message non bloquant
    fenetre.after(100, lambda: messagebox.showinfo("AG7 Resum Message", "Résumé en cours..."))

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

    summary_sentences = sorted(sentence_scores, key=sentence_scores.get, reverse=True)[:3]
    summary = ' '.join([str(sentence) for sentence in summary_sentences])
    texte_sortie.delete(1.0, tk.END)
    texte_sortie.insert(tk.END, summary)

def clear_text():
    texte_entree.delete(1.0, tk.END)
    texte_sortie.delete(1.0, tk.END)

def copy_summary():
    fenetre.clipboard_clear()
    fenetre.clipboard_append(texte_sortie.get("1.0", "end-1c"))

fenetre = tk.Tk()
fenetre.title("AG7 Resum")
fenetre.geometry('900x650')
fenetre.config(bg=couleur['backg'])
fenetre.resizable(False, False)

frame_top = tk.Frame(fenetre, width=900, height=70, bg=couleur['black'], bd=0)
frame_top.place(x=0, y=0)
txt_titre = tk.Label(fenetre, text="AG7 RESUME", font=("Chiller", 18, "bold"), fg=couleur['white'], bg=couleur['black'])
txt_titre.place(x=20, y=20)
menu_accueil = tk.Label(fenetre, text="Accueil", font=("Helvetica", 12), fg=couleur['white'], bg=couleur['black'])
menu_accueil.place(x=700, y=20)
menu_resumer = tk.Label(fenetre, text="Resumer", font=("Helvetica", 12), fg=couleur['red'], bg=couleur['black'])
menu_resumer.place(x=770, y=20)
txt_description = tk.Label(fenetre, text="Allez à l'essentiel dans vos textes. résumez                             en 1 clic", font=("Trebuchet MS", 18), fg=couleur['black'], bg=couleur['backg'])
txt_description.place(x=52, y=80)
txt_pertinant = tk.Label(fenetre, text="« pertinemment »", font=("Trebuchet MS", 18), fg=couleur['red'], bg=couleur['backg'])
txt_pertinant.place(x=520, y=80)

texte_entree = scrolledtext.ScrolledText(fenetre, height=20, width=44, font="Arial 12")
texte_entree.insert(1.0, "Collez ici votre texte ou votre article")
texte_entree.place(x=12, y=150)
texte_sortie = scrolledtext.ScrolledText(fenetre, height=20, width=44, font="Arial 12")
texte_sortie.place(x=453, y=150)

fenetre.bind('<Control-v>', lambda event: texte_entree.event_generate('<<Paste>>'))

tk.Button(fenetre, text="Charger", command=load_file, bg=couleur['white'], fg=couleur['black']).place(x=20, y=120)
tk.Button(fenetre, text="Coller", bg=couleur['ciel'], fg=couleur['white'], command=lambda: texte_entree.event_generate('<<Paste>>')).place(x=90, y=120)
tk.Button(fenetre, text="Résumer", command=summarize, bg=couleur['vert'], fg=couleur['white']).place(x=150, y=120)
tk.Button(fenetre, text="Vider", command=clear_text, bg=couleur['red'], fg=couleur['white']).place(x=230, y=120)
tk.Button(fenetre, text="Copier", command=copy_summary, bg=couleur['white'], fg=couleur['black']).place(x=810, y=120)

fenetre.mainloop()
