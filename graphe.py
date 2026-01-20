import requests
import json
import matplotlib.pyplot as plt


#tableau des données du nombre de types selon la génération
generation =   [{"Eau" :0,"Feu" : 0,"Plante" :0,"Sol" :0,"Roche" :0,"Acier" :0,"Glace" :0,"Électrik" :0,"Ténèbres" :0,"Dragon" :0,"Spectre" :0,"Psy" :0,"Normal" :0,"Combat" :0, "Poison":0, "Insecte": 0, "Vol": 0, "Fée": 0},
                {"Eau" :0,"Feu" : 0,"Plante" :0,"Sol" :0,"Roche" :0,"Acier" :0,"Glace" :0,"Électrik" :0,"Ténèbres" :0,"Dragon" :0,"Spectre" :0,"Psy" :0,"Normal" :0,"Combat" :0, "Poison":0, "Insecte": 0, "Vol": 0, "Fée": 0},
                {"Eau" :0,"Feu" : 0,"Plante" :0,"Sol" :0,"Roche" :0,"Acier" :0,"Glace" :0,"Électrik" :0,"Ténèbres" :0,"Dragon" :0,"Spectre" :0,"Psy" :0,"Normal" :0,"Combat" :0, "Poison":0, "Insecte": 0, "Vol": 0, "Fée": 0},
                {"Eau" :0,"Feu" : 0,"Plante" :0,"Sol" :0,"Roche" :0,"Acier" :0,"Glace" :0,"Électrik" :0,"Ténèbres" :0,"Dragon" :0,"Spectre" :0,"Psy" :0,"Normal" :0,"Combat" :0, "Poison":0, "Insecte": 0, "Vol": 0, "Fée": 0},
                {"Eau" :0,"Feu" : 0,"Plante" :0,"Sol" :0,"Roche" :0,"Acier" :0,"Glace" :0,"Électrik" :0,"Ténèbres" :0,"Dragon" :0,"Spectre" :0,"Psy" :0,"Normal" :0,"Combat" :0, "Poison":0, "Insecte": 0, "Vol": 0, "Fée": 0},
                {"Eau" :0,"Feu" : 0,"Plante" :0,"Sol" :0,"Roche" :0,"Acier" :0,"Glace" :0,"Électrik" :0,"Ténèbres" :0,"Dragon" :0,"Spectre" :0,"Psy" :0,"Normal" :0,"Combat" :0, "Poison":0, "Insecte": 0, "Vol": 0, "Fée": 0},
                {"Eau" :0,"Feu" : 0,"Plante" :0,"Sol" :0,"Roche" :0,"Acier" :0,"Glace" :0,"Électrik" :0,"Ténèbres" :0,"Dragon" :0,"Spectre" :0,"Psy" :0,"Normal" :0,"Combat" :0, "Poison":0, "Insecte": 0, "Vol": 0, "Fée": 0},
                {"Eau" :0,"Feu" : 0,"Plante" :0,"Sol" :0,"Roche" :0,"Acier" :0,"Glace" :0,"Électrik" :0,"Ténèbres" :0,"Dragon" :0,"Spectre" :0,"Psy" :0,"Normal" :0,"Combat" :0, "Poison":0, "Insecte": 0, "Vol": 0, "Fée": 0}]
        
#F
def graph(gr):
    Eau = []
    Feu = []
    Plante = []
    Acier = [] 
    Electrik = []
    Tenebre = []
    Psy = []
    Normal = []
    Combat = []
    Fée = []
    for i in range(0,8):
        Eau.append(gr[i]["Eau"])
        Feu.append(gr[i]["Feu"])
        Plante.append(gr[i]["Plante"])
        Acier.append(gr[i]["Acier"])
        Electrik.append(gr[i]["Électrik"])
        Tenebre.append(gr[i]["Ténèbres"])
        Psy.append(gr[i]["Psy"]) 
        Normal.append(gr[i]["Normal"])
        Combat.append(gr[i]["Combat"])
        Fée.append(gr[i]["Fée"]) 
    plt.plot(Eau, color = "blue")
    plt.plot(Feu, color = "red")
    plt.plot(Plante, color ="green")
    plt.plot(Acier, color ="grey")
    plt.plot(Electrik, color ="yellow")
    plt.plot(Tenebre, color ="black")
    plt.plot(Psy, color ="purple")
    plt.plot(Normal)
    plt.plot(Combat, color="brown")
    plt.plot(Fée, color="pink")
    plt.legend(["Eau","Feu","Plante","Acier","Électrik","Ténèbres","Psy","Normal","Combat","Fée"])
    plt.show()

def Pokegen():
    print(" L'affichage du graphique prend environ 3-4min à s'afficher :D ")
    for i in range(1,898):
        url = f"https://pokebuildapi.fr/api/v1/pokemon/{i}"
        r = requests.get(url)
        rDico = r.json()
        for elt in rDico["apiTypes"]:
            generation[rDico["apiGeneration"] - 1][elt["name"]] += 1
    return graph(generation)

Pokegen()


