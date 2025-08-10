from random import randint
from numpy import array
import maths
def regle_somme_vertical():
   global score
   for j in range(5):
       for i in range(5,0,-1):
           if m[i,j]==m[i-1,j]:
               m[i-1,j]*=2
               score+=m[i-1,j]
               m[i,j]=0
def regle_somme_horizontal():
    global score
    for i in range(6):
       for j in range(4):
           if m[i,j]==m[i,j+1]:
               m[i,j+1]*=2
               score+=m[i,j+1]
               m[i,j]=0
def regle_zero_vertical():
    for j in range(5):
        b=False
        while not b:
            b=True
            for i in range(5):
                if m[i,j]==0 and m[i+1,j]!=0:
                    m[i,j]=m[i+1,j]
                    m[i+1,j]=0
                    b=False
def regle_zero_horizontal():
    for i in range(6):
        b=False
        while not b:
            b=True
            for j in range(4):
                if m[i,j]!=0 and m[i,j+1]==0:
                    m[i,j+1]=m[i,j]
                    m[i,j]=0
                    b=False
def apply_regle():
    regle_zero_vertical()
    regle_somme_vertical()
    regle_zero_horizontal()
    regle_somme_horizontal()
    regle_zero_vertical()
    regle_zero_horizontal()
def remplir_matrice_initial():
    for i in range(5):
        for j in range(5):
            m[i,j]=2 ** randint(1,6)
            m[5,i]=0
def lose_game(a):
    i=0
    v=True
    while i<=4 and v:
        if m[5,i]==0 or m[5,i]==a:
           v=False
        else:
            i+=1
    return v
def verif_position(po,a):
    if not 0<=po<=4:
        return False
    elif m[5,po]==0 or m[5,po]==a:
        return True
    else:
        return False
def log2_mini():
    mini=m[0,4]
    for i in range(6):
        for j in range(5):
            if mini>=m[i,j] and m[i,j]!=0:
                mini=m[i,j]
    return round(maths.log2(mini))
def vider_matrice():
    x=log2_mini()
    for i in range(6):
        for j in range(5):
            if m[i,j] in range(2**x,2**(x+3)):
                m[i,j]=0
def help_me():
    vider_matrice()
    regle_zero_vertical()
    regle_zero_horizontal()
m=array([[int()]*5]*6)
score=0