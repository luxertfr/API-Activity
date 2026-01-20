import requests
import random as rand
from tkinter import *
from tkinter import messagebox
import json
import matplotlib.pyplot as plt
import random as rand
from tkinter import *

fenetre = Tk()
fenetre.title("Pokémon Quiz")
fenetre.geometry("800x600")

# API Fonction Pokémon
def get_pokemon():
    id = rand.randint(1, 398)
    url = f"https://pokebuildapi.fr/api/v1/pokemon/{id}"
    return requests.get(url).json()

# Fonctions verif
def check_type(p, ans):
    return any(ans.lower() == t["name"].lower() for t in p["apiTypes"])

def correct_type(p):
    return ", ".join([t["name"] for t in p["apiTypes"]])

def check_vit(p1, p2, ans):
    fastest = p1 if p1["stats"]["speed"] >= p2["stats"]["speed"] else p2
    return ans.lower() == fastest["name"].lower()

def correct_vit(p1, p2):
    return p1["name"] if p1["stats"]["speed"] >= p2["stats"]["speed"] else p2["name"]

def check_att(p1, p2, ans):
    strongest = p1 if p1["stats"]["attack"] >= p2["stats"]["attack"] else p2
    return ans.lower() == strongest["name"].lower()

def correct_att(p1, p2):
    return p1["name"] if p1["stats"]["attack"] >= p2["stats"]["attack"] else p2["name"]

def check_evo(p, ans):
    if not p["apiEvolutions"]:
        return ans.lower() == "aucune"
    return ans.lower() == p["apiEvolutions"][0]["name"].lower()

def correct_evo(p):
    return "Aucune" if not p["apiEvolutions"] else p["apiEvolutions"][0]["name"]

def check_preevo(p, ans):
    if not p.get("apiPreEvolution"):
        return ans.lower() == "aucune"
    return ans.lower() == p["apiPreEvolution"]["name"].lower()

def correct_preevo(p):
    return "Aucune" if not p.get("apiPreEvolution") else p["apiPreEvolution"]["name"]

# Liste question
questions = [
    {"text": "Quel est le type de {p1} ? ", "nb_pokemon": 1, "check": lambda p1, answer: check_type(p1, answer), "correct": lambda p1, p2=None: correct_type(p1)},
    {"text": "Quelle est l'évolution de {p1} ? ", "nb_pokemon": 1, "check": lambda p1, answer: check_evo(p1, answer), "correct": lambda p1, p2=None: correct_evo(p1)},
    {"text": "Quel Pokémon est le plus rapide entre {p1} et {p2} ? ", "nb_pokemon": 2, "check": lambda p1, p2, answer: check_vit(p1, p2, answer), "correct": lambda p1, p2: correct_vit(p1, p2)},
    {"text": "Quel Pokémon a la meilleure attaque entre {p1} et {p2} ? ", "nb_pokemon": 2, "check": lambda p1, p2, answer: check_att(p1, p2, answer), "correct": lambda p1, p2: correct_att(p1, p2)},
    {"text": "Quelle est la pré-évolution de {p1} ? ", "nb_pokemon": 1, "check": lambda p1, answer: check_preevo(p1, answer), "correct": lambda p1, p2=None: correct_preevo(p1)}
]

# Quiz Tkinter
class QuizApp:
    def __init__(self, master):
        self.master = master
        self.score = 0
        self.total_questions = 0
        self.current_question = 0
        self.current_q = None
        self.p1 = None
        self.p2 = None

        Label(master, text="Combien de questions souhaitez-vous répondre ?").pack()
        self.nb_entry = Entry(master)
        self.nb_entry.pack()
        Button(master, text="Commencer le Quiz", command=self.start_quiz).pack()

        self.question_label = Label(master, text="", font=("Arial", 14))
        self.question_label.pack(pady=20)
        self.answer_entry = Entry(master)
        self.answer_entry.pack()
        Button(master, text="Valider", command=self.check_answer).pack(pady=10)
        self.feedback_label = Label(master, text="", font=("Arial", 12))
        self.feedback_label.pack(pady=10)

    def start_quiz(self):
        try:
            self.total_questions = int(self.nb_entry.get())
        except ValueError:
            messagebox.showerror("Erreur", "Entrez un nombre valide")
            return
        self.score = 0
        self.current_question = 0
        self.next_question()

    def next_question(self):
        if self.current_question >= self.total_questions:
            messagebox.showinfo("Fin du Quiz", f"Score final : {self.score}/{self.total_questions}")
            self.question_label.config(text="")
            self.feedback_label.config(text="")
            return

        self.current_q = rand.choice(questions)
        self.p1 = get_pokemon()
        self.p2 = get_pokemon() if self.current_q["nb_pokemon"] == 2 else None

        if self.current_q["nb_pokemon"] == 2:
            self.question_label.config(text=self.current_q["text"].format(p1=self.p1["name"], p2=self.p2["name"]))
        else:
            self.question_label.config(text=self.current_q["text"].format(p1=self.p1["name"]))

        self.answer_entry.delete(0, END)
        self.feedback_label.config(text="")
        
    def check_answer(self):
        ans = self.answer_entry.get()
        if self.current_q["nb_pokemon"] == 2:
            correct = self.current_q["check"](self.p1, self.p2, ans)
            correct_ans = self.current_q["correct"](self.p1, self.p2)
        else:
            correct = self.current_q["check"](self.p1, ans)
            correct_ans = self.current_q["correct"](self.p1)
        if correct:
            self.feedback_label.config(text="Bonne réponse ")
            self.score += 1
        else:
            self.feedback_label.config(text=f"Mauvaise réponse, la bonne réponse était {correct_ans}")

        self.current_question += 1
        self.master.after(1000, self.next_question)  

QuizApp(fenetre)
fenetre.mainloop()