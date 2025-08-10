from numpy import array
l=array([int()]*100)
def maxi():
    remplir_tableau_a_partir_fichier()
    m=l[0]
    for i in range(1,len(l)):
        if l[i]>=m:
            m=l[i]
    return str(m)
def remplir_tableau_a_partir_fichier():
    F2=open("scores.txt","r")
    ch=F2.readline()
    i=0
    while ch!="":
        x=int(ch[:ch.find("|")])
        l[i]=x
        ch=ch[ch.find("|")+1:]
        i+=1
def remplir_score(x,y):
    F=open("scores.txt","a")
    if y<=99 :
        F.write(str(x)+"|")
    else:
        print("impossible d'insérer de nouveaux scores")
    F.close()
def vider_fichier():
    F1=open("scores.txt","w")