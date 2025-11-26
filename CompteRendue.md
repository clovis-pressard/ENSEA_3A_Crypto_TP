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
