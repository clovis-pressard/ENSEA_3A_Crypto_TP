from Crypto.Hash import MD5,SHA1
import re

def indiceCoincidence(text):
    length = len(text)
    print("Longueur du texte : " + str(length))
    alphabet = ["A","B","C","D","E","F","G","H","I","J","K","L","M","N","O","P","Q","R","S","T","U","V","W","X","Y","Z"]
    vigenere=[0]*len(alphabet)
    ic = 0
    for char in text:
        if(char in alphabet):
            #Permet de récupérer l'index de la lettre dans l'alphabet
            id=alphabet.index(char)
            vigenere[id]=vigenere[id]+1

    for i in range(len(alphabet)):
        ic = ic + vigenere[i]*(vigenere[i]-1)

    ic = ic/(length*(length-1))
    return ic


def remplace_non_alpha(text):
    # Remplacer les éléments non alphabétiques par rien
    remplacements = ["\n"," "]
    for r in remplacements:
        text=text.replace(r,"")
    return text

def liste_de_sous_sequence(texte,numSousSeq):

    sousSequence = []*numSousSeq

    for k in range(1,numSousSeq+1):
        sousseqk = [[0 for x in range(k)]for y in range(numSousSeq)] 
        
        for j in range(1,numSousSeq+1):
            listCar=[]
            for char in texte:
                id=texte.index(char)
                if(id%(j+1)==0):
                    listCar.append(char)
            sousSequence[k-1][j].append(listCar)
    
    print("Nombre de sous séquences : " + str(len(sousSequence)))
    return sousSequence


f = open('Exo3.txt', 'r')
#Récupère le contenu du fichier en supprimant les espaces
contenu = f.read()
contenu = remplace_non_alpha(contenu)

sousSeq = liste_de_sous_sequence(contenu,8)
for i in range(len(sousSeq)):
    resultat=indiceCoincidence(sousSeq[i])
    print("Pour k = " + str(i+1))
    print("Indice de coïncidence : " + str(resultat))
    print()

f.close()

