import tkinter as tk

root = tk.Tk()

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

canvas = tk.Canvas(root, width=200, height=100, highlightthickness=0)
canvas.pack()
round_rectangle(0, 0, 200, 100, radius=10, fill="#f0f0f0", outline="black")
text = tk.Text(root, bg="#f0f0f0", bd=0, highlightthickness=0)
text.place(x=10, y=10, width=180, height=80)

root.mainloop()


# import tkinter as tk

# class Application(tk.Frame):
#     def __init__(self, master=None):
#         super().__init__(master)
#         self.master = master
#         self.master.title("Barre de menu")
#         self.pack()
#         self.create_widgets()

#     def create_widgets(self):
#         # Créer la barre de menu
#         menubar = tk.Menu(self.master)
#         self.master.config(menu=menubar)

#         # Créer le menu Accueil
#         accueil_menu = tk.Menu(menubar)
#         menubar.add_cascade(label="Accueil", menu=accueil_menu)
#         accueil_menu.add_command(label="Aller à l'accueil", command=self.goto_accueil)

#         # Créer le menu Résumé
#         resume_menu = tk.Menu(menubar)
#         menubar.add_cascade(label="Résumé", menu=resume_menu)
#         resume_menu.add_command(label="Aller au résumé", command=self.goto_resume)

#         # Créer le frame Accueil
#         self.accueil_frame = tk.Frame(self.master)
#         self.accueil_frame.pack()
#         accueil_label = tk.Label(self.accueil_frame, text="Bienvenue sur la page d'accueil !")
#         accueil_label.pack()

#         # Créer le frame Résumé
#         self.resume_frame = tk.Frame(self.master)
#         self.resume_frame.pack()
#         resume_label = tk.Label(self.resume_frame, text="Voici le résumé de la page.")
#         resume_label.pack()

#         # Afficher le frame Accueil par défaut
#         self.accueil_frame.tkraise()

#     def goto_accueil(self):
#         # Afficher le frame Accueil
#         self.accueil_frame.tkraise()

#     def goto_resume(self):
#         # Afficher le frame Résumé
#         self.resume_frame.tkraise()

# root = tk.Tk()
# app = Application(master=root)
# app.mainloop()