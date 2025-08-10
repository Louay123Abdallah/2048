from PyQt5.QtWidgets import *
from PyQt5.uic import loadUi
from numpy import array
from random import randint
import regles,scores,maths
def remplir_QTableWidget_initial():
    regles.remplir_matrice_initial()
    for i in range(6):
        for j in range(5):
            fen.mat.setItem(i,j,QTableWidgetItem(str(regles.m[i,j])))
def remplir_matrice():
    for i in range(6):
        for j in range(5):
            fen.mat.setItem(i,j,QTableWidgetItem(str(regles.m[i,j])))
def remplir_a_partir_QTableWidgetItem():
    for i in range(6):
        for j in range(5):
            regles.m[i,j]=int(fen.mat.item(i,j).text())
def jouez():
    pn=fen.pn.text()
    if not(pn.isdecimal()):
        QMessageBox.critical(fen,"Erreur!","Veuillez saisir un entier!")
        QMessageBox.critical(fen,"Punition!","20 points ont été retirés de votre solde")
        regles.score-=20
    elif not(regles.verif_position(int(pn)-1,a)):
        QMessageBox.critical(fen,"Erreur!","Position non valide!!")
    else:
        if str(a)==fen.mat.item(5,int(pn)-1).text():
            fen.mat.setItem(5,int(pn)-1,QTableWidgetItem(str(a*2)))
        else:
            fen.mat.setItem(5,int(pn)-1,QTableWidgetItem(str(a)))
        generate_number()
        remplir_a_partir_QTableWidgetItem()
        regles.apply_regle()
def generate_number():
    global a
    if regles.score<=0 or int(maths.log2(regles.score))<=10:
        a=2**randint(1,6)
    else:
        a=2**randint(int(maths.log2(regles.score))-9,int(log2(regles.score))-5)
    fen.ng.setText(str(a))
def on_press_enter():
    jouez()
    remplir_matrice()
    fen.pn.clear()
    fen.crs.setText(str(regles.score))
    lose=regles.lose_game(a)
    if lose:
        QMessageBox.critical(fen,"Fin de Jeu!","Jeu terminée ,clickez sur le bouton play pour rejouer")
        fen.mat.clear()
        fen.crs.clear()
        scores.remplir_score(regles.score,nbs)
        regles.score=0
        fen.bss.setText(scores.maxi())
def Get_a_help():
    if regles.score<1024:
        QMessageBox.critical(fen,"Action impossible!","Interdit d'avoir aide avant d'éteindre 1024 points ou supérieur dans votre score")
    elif fen.nbh.text()=="0":
        QMessageBox.critical(fen,"Action impossible!","Vous avez consommez tous les aides fourni")
    else:
        regles.help_me()
        l=int(fen.nbh.text())-1
        fen.nbh.setText(str(l))
def Play():
    global nbs
    fen.mat.clear()
    fen.crs.clear()
    fen.pn.clear()
    fen.nbh.setText("3")
    remplir_QTableWidget_initial()
    generate_number()
    if regles.score>0:
        scores.remplir_score(regles.score,nbs)
        nbs+=1
    regles.score=0
    try:
        fen.pn.returnPressed.disconnect(on_press_enter)
    except:
        pass
    fen.pn.returnPressed.connect(on_press_enter)
    fen.bss.setText(scores.maxi())
    fen.help.clicked.connect(Get_a_help)
scores.vider_fichier()   
app=QApplication([])
fen=loadUi("Interface_2048.ui")
fen.show()
fen.play.clicked.connect(Play)
app.exec_()
nbs=-1