# Compte rendue du TP de Cryptographie

## Mise en place et rappel de python

Créer un environnement virtuel:  
    python3 -m venv <environment name>  
Pour activer l'environnement:  
    -sous linux:	source <environment name>/bin/activate

Ici l'environnement virtuel est envCrypto

## Exercice 1 : Découverte des fonctionsde hachage (MD5 et SHA-1)

### Question 1.1


### Question 1.2
On observe que  malgré une texte de taille plus que différente, on a tout de même la même taille en résultat du hachage.
On peut alors en déduire que le hachage ne permet pas seulement de crypté le message mais aussi de compressé un texte. Cela correspond bien à ce qui est décrit dans le cours cette taille fixe s'appelle l'empreinte ou le digeste.

### Question 1.3
On observe bien qu'a la suite d'un simple changement le résultat est totalement différent, changeant tout les caractères.
La propriété en cryptographie source de tout ces changement est l'effet avalanche.

### Question 1.4
Pour le MD5 et le SHA-1 il y a possibilité d'avoir des collisions, cela veut dire que deux entrées différentes peuvent produire le même hachage.

### Question 1.5
La fonction de hachage salée est une méthode pour les informations qui vont être hachés en ajoutant une donnée supplémtentaire pour empêcher que pour une même entrée on est la même empriente.
Cela permet d'éviter de force en testant toutes les solutions et en vérifiant le résultat du hachage pour en déduire le bon mot de passe.


## Exercice 2 : Analyse d'un certificat numérique

### Question 2.1
— Émetteur : Hellenic Academic and Research Institutions CA  

— Sujet : intranet.ensea.fr  

— Période de validité (Not Before / Not After)  
Pas avant : Tue, 26 Aug 2025 13:03:29 GMT  
Pas après : Wed, 26 Aug 2026 13:03:29 GMT  

— Clé publique et algorithme associé  

Algorithme  
Elliptic Curve  
Taille de la clé  
256  
Valeur publique  
04:9B:56:73:E0:42:7B:92:9C:52:67:43:12:66:D8:0D:1D:21:27:5B:C7:4B:3A:79:52:77:4B:EA:DE:55:6F:77:C9:FC:D3:C9:C5:E5:B4:6F:2B:DC:C1:7A:46:4E:FC:A9:44:50:00:F7:BC:92:92:9F:DB:F9:B3:3E:C9:91:90:55:FF  

— Algorithme de signature  

Algorithme de signature
SHA-256 ECDSA  

— Empreinte (Fingerprint)  

SHA-256  
11:F5:A6:09:E7:D7:87:28:F9:97:F7:C9:42:12:B8:24:96:A7:DD:F3:38:E5:29:9C:3D:6B:80:0F:E2:98:6B:98  
SHA-1  
96:9C:82:42:B4:BA:E4:23:AB:4D:89:36:45:33:40:99:47:82:EC:CE  


### Question 2.2
L'autorité de certification (CA) est unt entité qui valide l'identité numérique de sites web, d'addresses électroniques, d'entreprises ou d'individues.  
Ces cette autorité qui fournis les clés pour lier lees clés publiques à l'identité des certifié.  

### Question 2.3

### Question 2.4

### Question 2.5

### Question 2.6

## Exercice 3 :

## Exercice 4 : 


## Exercice 5 :

### Question 5.1:
- ciphertext : c'est le texte illisible qui réulte du chiffrement d'un texte
- iv : ou vecteur d'initialisation, c'est un bloc de bits combiné avec le premier bloc de données lors d'une opération de chiffrement.
- algorithm : cela correspond à la fonction de dérivation de clé choisi
- iterations : c'est le nombre de fois que l'on va faire l'opérations.
- salt : Cela permet de rajouter de la complexité dans notre chiffrement

### Question 5.2:

