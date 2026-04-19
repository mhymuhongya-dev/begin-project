import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
from nltk.corpus import stopwords
from nltk.tokenize import sent_tokenize
import spacy
from spacy.lang.fr.stop_words import STOP_WORDS

nlp = spacy.load('fr_core_web_sm')
parser = French()

couleur={'ciel': '#00a8ff',
        'purple': '#800080',
        'white': '#FFFFFF',
        'black': '#000000',
        'bleu': '#1C2833',
        'red': '#FF5733',
        'backg': '#FAFAFA',
        'vert': '#037300',
        'avatar': '#77c275',
        'blanc': '#EBEDEF'}

fenetre = Tk()
fenetre.title("AG7 Resum")
fenetre.geometry('900x650')
fenetre.config(bg=couleur['backg'])
fenetre.resizable(width = False, height = False)

frame_top = Frame(fenetre, width=900, height=70, bg=couleur['black'], bd=0)
frame_top.place(x=0, y=0)

def load_file():
    file_path = filedialog.askopenfilename()
    with open(file_path, 'r') as file:
        texte_entree.delete(1.0, tk.END)
        texte_entree.insert(tk.END, file.read())

def summarize():
    text = texte_entree.get(1.0, tk.END)
    doc = nlp(text)
    word_frequencies = {}
    for word in doc:
        if word.text.lower() not in STOP_WORDS:
            if word.text.lower() not in word_frequencies.keys():
                word_frequencies[word.text] = 1
            else:
                word_frequencies[word.text] += 1
    max_frequency = max(word_frequencies.values())
    for word in word_frequencies.keys():
        word_frequencies[word] = word_frequencies[word] / max_frequency
    sentence_list = [sentence for sentence in doc.sents]
    sentence_scores = {}
    for sentence in sentence_list:
        for word in sentence:
            if word.text in word_frequencies.keys():
                if sentence not in sentence_scores.keys():
                    sentence_scores[sentence] = word_frequencies[word.text]
                else:
                    sentence_scores[sentence] += word_frequencies[word.text]
    summary_sentences = sorted(sentence_scores, key=sentence_scores.get, reverse=True)[:3]
    summary = ' '.join([str(sentence) for sentence in summary_sentences])
    texte_sortie.delete(1.0, tk.END)
    texte_sortie.insert(tk.END, summary)

def resumer():
    messagebox.showinfo("AG7 Resumeur", "Attendez un moment")
    time.sleep(5)

    texte_long = texte_entree.get("1.0", END)

    mots_important = []
    mots = word_tokenize(texte_long.lower())
    pos_tags = pos_tag(mots)
    for mot, pos in pos_tags:
        if pos in ['NN', 'NNS', 'VB', 'VBD', 'VBG', 'VBN', 'VBP', 'VBZ', 'JJ', 'JJR', 'JJS']:
            mots_important.append(mot)

    mots_vide = set(stopwords.words('french'))
    mots_filtres = [mot for mot in mots_important if mot not in mots_vide]

    phrases = sent_tokenize(texte_long)
    scores = {}
    for phrase in phrases:
        for mot in mots_filtres:
            if mot in phrase:
                if phrase not in scores:
                    scores[phrase] = 1
                else:
                    scores[phrase] += 1

    nombre_phrases = 3
    phrases_resumees = [phrase for phrase, score in sorted(scores.items(), key=lambda x: x[1], reverse=True)[:nombre_phrases]]

    phrase_initiale = ""
    meilleur_score = 0
    for phrase in phrases_resumees:
        if scores[phrase] > meilleur_score:
            phrase_initiale = phrase
            meilleur_score = scores[phrase]

    texte_sortie.delete("1.0", END)
    texte_sortie.insert(END, phrase_initiale.capitalize() + " " + ' '.join(phrases_resumees))


txt_titre = Label(fenetre, text = "AG7 RESUME", font=("Chiller", 18,"bold"), fg=couleur['white'], bg = couleur['black'])
txt_titre.place(x=20, y=20)

menu_accueil = Label(fenetre, text = "Accueil", font=("Helvetica", 12), fg=couleur['white'], bg = couleur['black'])
menu_accueil.place(x=700, y=20)

menu_resumer = Label(fenetre, text = "Resumer", font=("Helvetica", 12), fg=couleur['red'], bg = couleur['black'])
menu_resumer.place(x=770, y=20)

txt_description = Label(fenetre, text = "Allez à l\'essentiel dans vos textes. résumez                             en 1 clic", font=("Trebuchet MS", 18), fg = couleur['black'], bg = couleur['backg'])
txt_description.place(x=52, y=100)

txt_pertinant = Label(fenetre, text="« pertinemment »", font=("Trebuchet MS", 18), fg = couleur['red'], bg = couleur['backg'])
txt_pertinant.place(x=520, y=100)

def round_rectangle(x1, y1, x2, y2, radius=25, **kwargs):
    points = [x1+radius, y1,
              x1+radius, y1,
              x2-radius, y1,
              x2-radius, y1,
              x2, y1,
              x2, y1+radius,
              x2, y1+radius,
              x2, y2-radius,
              x2, y2-radius,
              x2, y2,
              x2-radius, y2,
              x2-radius, y2,
              x1+radius, y2,
              x1+radius, y2,
              x1, y2,
              x1, y2-radius,
              x1, y2-radius,
              x1, y1+radius,
              x1, y1+radius,
              x1, y1]
    return canvas.create_polygon(points, **kwargs, smooth=True)

texte_entree = scrolledtext.ScrolledText(fenetre, height=20, width=44, padx=10, pady=10, font="Arial 12")
texte_entree.insert("1.0","Collez ici votre texte ou votre article")
texte_entree.place(x=12, y=250)

frame_resumer = Frame(fenetre, width=440, height=90, bg=couleur['white'], bd=0)
frame_resumer.place(x=12, y=160)

paste_button = Button(fenetre, text="Coller", bg=couleur['white'], fg=couleur['black'],activebackground = couleur['red'], relief="solid", borderwidth=2, font=("Helvetica", 12))
paste_button.place(x=22, y=175)

fenetre.bind('<Control-v>', lambda event: texte_entree.event_generate('<<Paste>>'))
paste_button.config(command=lambda:texte_entree.event_generate('<<Paste>>'))

def clear_text():
    texte_entree.delete('1.0', END)
    texte_sortie.delete('1.0', END)

vider_button = Button(fenetre, text="Vider", bg=couleur['white'], fg=couleur['black'], activebackground = couleur['red'], relief="solid", borderwidth=2, font=("Helvetica", 12), command=clear_text)
vider_button.place(x=82, y=175)

bouton_resumer = Button(fenetre, text="Résumer", pady=2, fg=couleur['white'], bg=couleur['vert'], width=10, bd=0, font=("Helvetica", 12), command=resumer)
bouton_resumer.place(x=340, y=175)

txt_limite = Label(fenetre, text = "Pas de limite de caractères", font=("Arial", 10), fg=couleur['black'], bg = couleur['white'])
txt_limite.place(x=22, y=220)

texte_sortie = scrolledtext.ScrolledText(fenetre, height=20, width=44, padx=10, pady=10, font="Arial 12")
texte_sortie.place(x=453, y=210)

frame_sortie = Frame(fenetre, width=430, height=50, bg=couleur['white'], bd=0)
frame_sortie.place(x=453, y=160)

copy_button = Button(fenetre, text="Copier", bg=couleur['white'], fg=couleur['black'], activebackground = couleur['red'], relief="solid", borderwidth=2, font=("Helvetica", 12))

command=lambda: fenetre.clipboard_append(output_text.get("1.0","end-1c"))
copy_button.place(x=810, y=170)

fenetre.mainloop()
