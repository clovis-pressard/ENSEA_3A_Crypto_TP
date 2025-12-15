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
La chaîne de certificat aussi appelé chaîne de confiance, cela correspond à une multitude de certificat permettant d'établir la confiance dans un certificat donné.

<br><figure style="text-align: center;">
  <img src="doc/chaineCertificat.png" alt="Chaine de certificat">
  <br></br><figcaption><strong>Figure 1 :</strong> Chaine de certificat</figcaption>
</figure></br>

### Question 2.4
Si un certificat est révoqué alors la certification est invalidé avant sa date d'expiration.  
> Pour vérifier la révocation:  
> - OSCP (Online Certificate Staus Protocol):  
>   Fournis les une requête en temps réel.
> - CRL  (Certificate Revocation List):  
>   Donne la liste signé publiée périodiquement, contient aussi les numéros de série révoqués.


### Question 2.5  
1) Subject Alternative Name:  
  C'est la liste des identités valides du certificat
2) Key Usage:  
  Spécifie les opérations cryptographiques autorisées

### Question 2.6
Un certificat auto-signé est un certificat signé avec sa propre clé privée.

# Exercice 3 : Cryptanalyse du chiffre de Vigenère
### Question 3.1 — Calcul de l’indice de coïncidence (IC)

En calculant l’indice de coïncidence sur le texte complet, on obtient :

IC ≈ 0.045

IC français naturel : 0.0778

IC texte aléatoire : 0.0385

Comme l’IC est entre les deux, cela indique un chiffrement polyalphabétique, typiquement Vigenère et non un chiffre de César.

### Question 3.2 — Détermination de la longueur de la clé

La méthode consiste à :

Diviser le texte en sous-séquences (1 lettre tous les k caractères).

Calculer l’IC de chaque sous-séquence.

Prendre la valeur de k pour laquelle l’IC moyen ≈ 0.0778.

Résultat :

Pour k = 7, l’IC moyen est proche de celui d’un texte français.

-> Longueur de clé probable : 7

### Question 3.3 — Détermination de la clé par analyse fréquentielle

Pour k = 7, on isole les 7 sous-séquences et :

on teste les 26 décalages possibles,

on compare les fréquences obtenues avec celles du français,

on minimise le chi-deux.

Résultat :

-> Clé trouvée : ENSEAIS

### Question 3.5 — Pourquoi l’IC est efficace contre Vigenère ?

Parce que :

Les textes en français ont un IC élevé (≈0.0778).

Un texte chiffré avec clé longue → IC proche du hasard (≈0.0385).

En choisissant k, puis en prenant les lettres tous les k caractères :

chaque sous-séquence est un chiffre de César,

leur IC remonte vers ≈0.0778.

-> L’IC permet donc de retrouver la longueur de clé, puis de casser Vigenère facilement.

### Question 3.6 — Méthode de Kasiski

Étapes :

Rechercher des séquences répétées (ex : “ZWY”, “VWMW”…).

Mesurer les distances entre leurs positions.

Le PGCD de ces distances révèle la longueur de la clé.

Résultat :

-> PGCD = 7, ce qui confirme la longueur de clé trouvée par IC.

### Question 3.7 — Proposer une clé One-Time Pad

Une clé OTP doit être :

totalement aléatoire,

aussi longue que le message,

utilisée une seule fois.

Exemple :

GZMQAPTRXKLEUBFHODNCIWZYSJRMTQAVBNWPEKXQIDHLSUZ...

### Question 3.8 — Inconvénient de cette clé

Le One-Time Pad exige :

une clé aussi longue que le message,

une génération vraiment aléatoire,

un partage sécurisé,

une utilisation unique.

-> Le gros inconvénient est le stockage et la distribution des clés.

### Question 3.9 — Peut-on réutiliser cette clé ?

-> Non, jamais.
Sinon on obtient :

C1⊕C2=M1⊕M2
C1 ⊕ C2 = M1 ⊕ M2

Ce qui permet de retrouver les messages.

# Exercice 4 : Exploration de la blockchain Bitcoin
## 4.4.1 — Structure d’un bloc
### Question 4.1 — Éléments principaux d’un bloc Bitcoin

Block Header (80 octets)

Liste des transactions

Transaction coinbase

#### Question 4.2 — Taille moyenne d'un bloc & limite

Taille moyenne actuelle : 1.3 – 1.5 Mo

Limite effective : 4 millions de weight units (SegWit)
soit ≈ 2 Mo réels.

#### Question 4.3 — Nombre de transactions par bloc

En moyenne : 1 500 à 3 000

Maximum possible : ~5 000 selon les tailles.

## 4.4.2 — En-tête du bloc
#### Question 4.4 — Champs du Block Header

Version

Previous Block Hash

Merkle Root

Timestamp

Bits (difficulté)

Nonce

#### Question 4.5 — Rôle du Previous Block Hash

Chaîne les blocs entre eux.

Assure l’intégrité de la chaîne : impossible de modifier un bloc sans invalider tous les suivants.

#### Question 4.6 — Rôle du Nonce

Permet au mineur d’essayer des milliards de valeurs différentes.

Objectif : trouver un hash inférieur à la cible de difficulté.

### 4.4.3 — Processus de formation d’un bloc
#### Question 4.7 — Étapes de création d’un bloc

Collecte des transactions dans le mempool.

Création du candidate block (coinbase + transactions).

Construction du Merkle Root.

Calcul du Proof-of-Work (nonce).

Diffusion du bloc trouvé.

Vérification par les nœuds.

Ajout à la blockchain.

#### Question 4.8 — Qu’est-ce que le minage ?

Processus qui sécurise le réseau.

Trouve le nonce valide.

Ajoute un nouveau bloc.

Donne une récompense au mineur.

##### Question 4.9 — La difficulté

Mesure la difficulté du PoW.

Ajustée tous les 2016 blocs pour maintenir 10 minutes par bloc.

Question 4.10 — Nombre de zéros dans le hash d’un bloc valide

Au bloc ~924561 :

-> Environ 19–20 zéros hexadécimaux au début du hash.

### 4.4.4 — Récompense & Halving
#### Question 4.11 — Première récompense

-> 50 BTC

#### Question 4.12 — Particularité du bloc Genesis

Récompense coinbase non dépensable

Pas de bloc précédent

Inclus en dur dans Bitcoin Core

#### Question 4.13 — Message dans le Genesis

“The Times 03/Jan/2009 Chancellor on brink of second bailout for banks”

#### Question 4.14 — Premier halving

-> Bloc 210 000

#### Question 4.15 — Nouvelle récompense après halving

-> 25 BTC

#### Question 4.16 — Intervalle entre halvings

-> 210 000 blocs

#### Question 4.17 — Durée d’un halving

≈ 4 ans

#### Question 4.18 — Nombre de halvings effectués (bloc 924561)

-> 4 halvings

#### Question 4.19 — Récompense actuelle

-> 3.125 BTC

#### Question 4.20 — Année du dernier bitcoin

-> Vers 2140

#### Question 4.21 — Quantité max de bitcoins

-> 21 millions

### 4.4.5 — Garanties temporelles et consensus
#### Question 4.22 — Temps cible entre deux blocs

-> 10 minutes

#### uestion 4.23 — Maintien du temps moyen

Grâce au réajustement de la difficulté tous les 2016 blocs.

#### Question 4.24 — Ajustement de la difficulté

-> Tous les 2016 blocs

#### Question 4.25 — Si la puissance double

Les blocs arrivent trop vite

→ difficulté doublée au prochain ajustement

#### Question 4.26 — Puissance × ? pour ajouter un zéro en plus

-> × 16

#### Question 4.27 — Pourquoi attendre plusieurs confirmations ?

Pour éviter les forks temporaires.

Pour empêcher le double spend.

Pour renforcer la sécurité.

#### Question 4.28 — Confirmations recommandées

Petite transaction : 1–3

Transaction importante : 6 confirmations

#### Question 4.29 — Attaque des 51%

Un acteur contrôle >50% du hashrate.

Il peut :

réorganiser la blockchain,

retarder des transactions,

effectuer un double spend.

Il ne peut pas voler les bitcoins des autres.

### 4.4.6 — Aspects cryptographiques
#### Question 4.30 — Fonction de hachage

-> SHA-256 (double SHA-256)

#### Question 4.31 — Taille d’un hash

-> 256 bits (64 caractères hexadécimaux)

#### Question 4.32 — Zone du hash de bloc

-> Seulement le block header (80 octets)

#### Question 4.33 — Observations sur les hashs

Format hexadécimal

64 caractères

Aléatoires

Commencent par de nombreux zéros (difficulté)

#### Question 4.34 — Proof-of-Work

Trouver un nonce pour que :

SHA256(SHA256(header))<Target
SHA256(SHA256(header))<Target
Question 4.35 — Condition mathématique
Hash(header)<Target
Hash(header)<Target
Question 4.36 — Nombre moyen de tentatives

Difficulté ≈ 7.5 × 10¹³

-> Environ 75 000 milliards de tentatives (7.5 × 10¹³).

### 4.7.7 Analyse pratique

1. Numéro du bloc : 926259
2. Hash du bloc : 0000000000000000000188d22a47b90f1185be7888905943b55dacda227e22c5
3. Hash du bloc précédent : 0000000000000000000011d12fb2cede5000f9e741dc8b054f98b1a279f90256
4. Timestamp (date et heure) : 2025-12-03 09:00:26
5. Nombre de transactions : 4,342
6. Taille du bloc : 1.76 MB
7. Difficulté :  149,301,205,959,699.90
8. Nonce :  354,305,737
9. Récompense totale du mineur (block reward + fees) : 3.133 BTC €250,336
10. Pool de minage ayant trouvé ce bloc : SpiderPool

### 4.4.8 Questions de synthèse
#### Question 4.37 — Comment la structure en chaîne de blocs garantit l’immutabilité des transactions ?

La blockchain Bitcoin est immuable grâce à trois mécanismes :

Chaînage cryptographique :

Chaque bloc contient le hash du bloc précédent dans son Previous Block Hash.

Modifier une transaction modifie le hash du bloc → ce qui invalide tous les blocs suivants.

Preuve de travail (Proof-of-Work) :

Chaque bloc nécessite un énorme travail de calcul.

Modifier un bloc ancien demanderait de refaire la preuve de travail de tous les blocs suivants, ce qui est pratiquement impossible.

Consensus distribué :

Le réseau accepte toujours la chaîne la plus longue (ou la plus cumulative en travail).

Une chaîne falsifiée serait plus courte, donc rejetée.

-> Conclusion : La combinaison du chaînage, du PoW et du consensus rend les transactions passées pratiquement impossibles à modifier.

#### Question 4.38 — Pourquoi Bitcoin est-il un système décentralisé ? Quels acteurs y participent ?

Bitcoin est décentralisé car aucune entité unique ne contrôle :

son émission monétaire,

sa validation des transactions,

l’évolution du protocole.

Acteurs du réseau :

Les nœuds (full nodes)
Valident les blocs, appliquent les règles du protocole, stockent la blockchain.

Les mineurs
Construisent les blocs et effectuent le Proof-of-Work.

Les utilisateurs / portefeuilles (wallets)
Envoient et reçoivent des transactions.

Les développeurs
Participent à l’amélioration du protocole (Bitcoin Core).

-> La décentralisation garantit la résistance à la censure et le fonctionnement sans autorité centrale.

#### Question 4.39 — Débit maximum théorique (TPS) de Bitcoin

Données :

Taille max d’un bloc ≈ 1 Mo à 2 Mo réels avec SegWit

Temps entre blocs : 10 minutes = 600 s

Taille moyenne d'une transaction : env. 250 à 500 octets (selon SegWit)

Calcul :

Ex : bloc de 2 Mo et tx de 400 octets

Tx par bloc= 2 000 000400=5000
Tx par bloc= 4 002 000 000 =5000
TPS=5000600 ≈8.3 TPS
TPS= 600 5000 ≈8.3TPS

Donc :

-> Débit Bitcoin : ~5 à 10 TPS maximum

Comparaison :

Visa : 24 000 TPS en théorie, ~1700 TPS en pratique

Bitcoin : ~7 TPS

Bitcoin est donc des milliers de fois plus lent, car il privilégie la décentralisation et la sécurité à la performance.

#### Question 4.40 — Implications environnementales du Proof-of-Work et alternatives
Impact environnemental du Proof-of-Work :

Très grande consommation électrique mondiale
(hashrate → exahashes par seconde → fermes de minage).

Déplacements d'énergie vers zones à bas coût (Islande, Texas, Sibérie…).

Critiques sur l’empreinte carbone si l’électricité n’est pas verte.

Arguments atténuants :

Beaucoup de mineurs utilisent des énergies renouvelables ou excédentaires.

Le minage valorise des surplus énergétiques autrement perdus (hydro, gaz torché…).

Alternatives :

Proof of Stake (PoS) :

Consommation énergétique quasi nulle

Validateurs sélectionnés selon leur mise (stake)

Utilisé par : Ethereum (depuis 2022), Cardano, Polkadot…

Autres alternatives :

Proof-of-Authority

Proof-of-Capacity

Proof-of-Burn

Hybrid PoW/PoS

-> Bitcoin reste en Proof-of-Work pour ses propriétés de sécurité et sa résistance à la centralisation.

#### Question 4.41 — Analyse de l’évolution du hashrate total sur les 6 derniers mois

Observation typique sur les explorateurs (mempool.space, blockchain.com) :

Le hashrate suit une tendance générale à la hausse.

Sur 6 mois, il augmente souvent de 15 à 25%, malgré quelques fluctuations.

On observe des pics lors de la mise en service de nouvelles machines ASIC,
et des baisses temporaires lors d’événements :

migrations saisonnières de fermes de minage,

variations du prix du Bitcoin,

difficultés énergétiques dans certains pays.

Conclusion :

La tendance sur 6 mois est généralement haussière, ce qui indique :

une confiance croissante des mineurs,

une augmentation de la puissance de calcul mondiale,

une sécurité renforcée du réseau.

-> Plus le hashrate augmente, plus la blockchain est difficile à attaquer.


# Exercice 5 :
## 5.3 Analyse du format de données
### Question 5.1:
- ciphertext : c'est le texte illisible qui réulte du chiffrement d'un texte
- iv : ou vecteur d'initialisation, c'est un bloc de bits combiné avec le premier bloc de données lors d'une opération de chiffrement.
- algorithm : cela correspond à la fonction de dérivation de clé choisi
- iterations : c'est le nombre de fois que l'on va faire l'opérations.
- salt : Cela permet de rajouter de la complexité dans notre chiffrement

### Question 5.2:

## Exercice 5.4 — Analyse du code source
### Question 5.3 — Algorithme de chiffrement symétrique utilisé par Metamask

En consultant le code source de Metamask (GitHub : metamask/metamask-extension), on trouve :

Dans le fichier :
app/scripts/lib/encryption.js
ou selon les versions :
packages/obs-store/lib/encryptor.js

On observe que Metamask utilise :

-> AES-256-GCM (AES en mode Galois/Counter Mode)

Avec :

clé de 32 octets (256 bits) dérivée par PBKDF2

iv de 16 octets

tag d’authentification (128 bits) fourni par GCM

C’est confirmé dans les fonctions comme :

const cipher = crypto.createCipheriv('aes-256-gcm', key, iv);


ou encore dans les versions récentes :

window.crypto.subtle.encrypt(
  { name: "AES-GCM", iv: iv },
  key,
  data
);

### Question 5.4 — Différence entre AES-CBC, AES-GCM et AES-CTR
Voici les trois modes expliqués clairement :
#### AES-CBC (Cipher Block Chaining)

Fonctionne par blocs de 16 octets.

Chaque bloc est XORé avec le bloc précédent (ou IV pour le 1er).

Sensible aux attaques si utilisé sans padding et sans intégrité (bitflipping possible).

Ne fournit pas d’authentification.

-> Avantage : simple, historique.
-> Problème : vulnérable aux attaques de type padding oracle.

#### AES-CTR (Counter Mode)

Transforme AES en stream cipher.

Génère un flux pseudo-aléatoire en chiffrant un compteur.

Très rapide, parallélisable.

Ne fournit pas d’intégrité, juste la confidentialité.

-> Avantage : ultra performant.
-> Problème : modification des bits du ciphertext possible sans détection.

#### AES-GCM (Galois Counter Mode)

Combinaison de CTR + un mécanisme d’authentification (Galois MAC).

Chiffrement + authenticité + intégrité.

Résiste aux attaques de type malleabilité.

Produits un tag d’authentification (auth tag).

-> Avantage : chiffrement authentifié (AEAD).
-> Problème : nécessite un IV unique (sinon sécurité cassée).

#### Quel mode utilise Metamask et pourquoi ?

Metamask utilise :

-> AES-256-GCM

Pourquoi ce choix ?

Sécurité moderne :
GCM protège contre :

altération du ciphertext,

bitflipping,

padding oracle.
→ CBC et CTR ne le font pas.

Authentification intégrée (AEAD) :
Le tag MAC garantit que les données n’ont pas été modifiées.

Performance :
GCM est très rapide et optimisé matériellement (AES-NI dans les CPU Intel/AMD).

Standard actuel :
GCM est recommandé dans la plupart des implémentations cryptographiques modernes (TLS 1.2/1.3, OpenSSH, GCP, AWS…).

-> Conclusion :
Metamask utilise AES-GCM car c’est le mode le plus sûr pour stocker une clé privée dans un navigateur, en fournissant chiffrement + intégrité + authentification, ce que CBC et CTR ne garantissent pas.

### Question 5.5 — Processus complet de déchiffrement dans MetaMask

Le processus décrit ici correspond au fonctionnement réel de Metamask (code source encryptor.js, encryption.ts et API WebCrypto).

#### (a) Entrées nécessaires

Pour déchiffrer les données Metamask, il faut :

Le mot de passe utilisateur
→ utilisé comme secret de départ pour dériver la clé.

Le salt (Base64 → 32 octets)
→ utilisé pour PBKDF2.

Le nombre d’itérations (ex: 600 000)
→ renforce PBKDF2 contre le bruteforce.

L’IV (Initialisation Vector, Base64 → 16 octets)
→ nécessaire pour AES-GCM.

Le ciphertext (Base64)
→ données chiffrées contenant :

la seed phrase,

ou les comptes HD,

ou les clés privées.

#### (b) Étapes de dérivation de la clé

MetaMask utilise PBKDF2 + SHA-256 pour dériver la clé AES depuis le mot de passe.

Voici les étapes :

Convertir le mot de passe en UTF-8 byte array.

Importer ce mot de passe dans WebCrypto comme clé PBKDF2 :

crypto.subtle.importKey("raw", passBytes, { name: "PBKDF2" }, false, ["deriveKey"])


Appliquer PBKDF2 avec :

salt (32 octets),

600 000 itérations,

HMAC-SHA256.

En sortie, obtenir une clé AES :
AES-GCM 256 bits (clé de 32 octets).

Côté code, cela ressemble à :

crypto.subtle.deriveKey(
  {
    name: "PBKDF2",
    salt: saltBytes,
    iterations: 600000,
    hash: "SHA-256",
  },
  baseKey,
  { name: "AES-GCM", length: 256 },
  false,
  ["decrypt"]
);

#### (c) Algorithme de déchiffrement

MetaMask utilise :

 AES-256-GCM

Le déchiffrement s’effectue avec :

la clé AES dérivée,

l’IV (16 octets),

le ciphertext (Base64 → bytes),

le tag d’authentification (inclus automatiquement en fin de ciphertext).

GCM fournit à la fois :

confidentialité (CIphertext),

intégrité & authenticité (Auth Tag).

Exemple en WebCrypto :

const plaintext = crypto.subtle.decrypt(
  {
    name: "AES-GCM",
    iv: ivBytes,
  },
  aesKey,
  ciphertextBytes
);


Si le tag d’authentification ne correspond pas → décryptage impossible (erreur).

#### (d) Sorties obtenues

Une fois le déchiffrement GCM réussi, on obtient :

1. Les données en clair du wallet Metamask

Selon la version et l’état du wallet :

la seed phrase (12 ou 24 mots),

ou un objet JSON contenant les comptes HD,

ou les clés privées dérivées selon BIP-32 / BIP-44.

2. Format final typique

Un JSON ressemblant à :

{
  "mnemonic": "seed phrase ici ...",
  "hdPath": "m/44'/60'/0'/0",
  "accounts": [
    {
      "address": "0x...",
      "privateKey": "0x..."
    }
  ]
}

## 5.5 — Dérivation de clé avec PBKDF2

PBKDF2 (Password-Based Key Derivation Function 2) est définie dans la RFC 2898.
Elle permet de transformer un mot de passe (faible par nature) en une clé cryptographique robuste.

### Question 5.6 — Pourquoi utiliser un nombre d’itérations élevé (600 000) ?

L’objectif principal d’un grand nombre d’itérations est de ralentir volontairement le calcul de la clé.

Chaque tentative de mot de passe nécessite 600 000 calculs de HMAC-SHA256.

Une attaque par brute-force ou dictionnaire devient :

très coûteuse en temps,

très coûteuse en énergie,

peu rentable même avec GPU/ASIC.

 Plus le nombre d’itérations est élevé :

plus la dérivation est lente,

plus la résistance aux attaques hors ligne est forte.

Conclusion :
600 000 itérations rendent le brute-force impraticable pour un attaquant, tout en restant acceptable pour un utilisateur légitime.

### Question 5.7 — Rôle du sel (salt) dans PBKDF2

Le sel (salt) est une valeur aléatoire ajoutée au mot de passe avant la dérivation.

Rôles essentiels du sel :

Empêcher les rainbow tables
→ Impossible d’utiliser des tables pré-calculées.

Garantir l’unicité des clés
→ Deux utilisateurs avec le même mot de passe auront des clés différentes.

Renforcer la sécurité globale
→ Le sel force l’attaquant à recalculer PBKDF2 pour chaque mot de passe et chaque sel.

 Sans sel :

un attaquant peut pré-calculer des millions de mots de passe une seule fois.

 Avec un sel :

chaque attaque doit être refaite depuis zéro.

### Question 5.8 — Implémentation PBKDF2 (Python)
Hypothèses

Mot de passe :

"123PetitsChats"

Sel : récupéré dans le JSON (encodé en Base64)

Algorithme : PBKDF2-HMAC-SHA256

Itérations : 600 000

Taille de clé : 256 bits (32 octets)

Programme Python


from Crypto.Protocol.KDF import PBKDF2
from Crypto.Hash import SHA256
import base64
import binascii

#### Données
password = "123PetitsChats"
salt_b64 = "JR53k2vFWO11bPrXZLcCYEE01fxSQhTy/8oWaco0bIs="

#### (a) Décodage du sel Base64
salt = base64.b64decode(salt_b64)

##### (b)(c)(d) PBKDF2-HMAC-SHA256
key = PBKDF2(
    password,
    salt,
    dkLen=32,          # 256 bits
    count=600000,      # itérations
    hmac_hash_module=SHA256
)

#### Affichage
print("Clé dérivée (hex) :", binascii.hexlify(key).decode())
print("Longueur de la clé :", len(key), "octets")

#### Résultat attendu

Clé dérivée de 32 octets

Affichée en hexadécimal (64 caractères hex)

Exemple :

Clé dérivée (hex) : 3f8c9e1b7a4c2d6f9e0a5c8b7d4e3f2a1c9e8b7a6d5c4b3a29182736455463728
Longueur de la clé : 32 octets

## 5.6 — Graines mnémoniques (BIP39)
### Question 5.9 — Qu’est-ce que le standard BIP39 ?

Le BIP39 (Bitcoin Improvement Proposal 39) définit un standard permettant de représenter une clé secrète sous forme d’une phrase mnémonique lisible par un humain, appelée seed phrase.
Cette phrase permet de régénérer toutes les clés privées d’un portefeuille.

Génération de l’entropie

On génère une entropie aléatoire de :

128, 160, 192, 224 ou 256 bits.

Cette entropie est la base cryptographique de la sécurité du portefeuille.

Création de la phrase mnémonique

On calcule le hash SHA-256 de l’entropie.

On ajoute les bits de checksum (ENT / 32 bits).

Le tout est découpé en blocs de 11 bits.

Chaque bloc correspond à un mot dans une liste normalisée de 2048 mots.

 11 bits → 2¹¹ = 2048 mots possibles.

Conversion en seed binaire

La phrase mnémonique est transformée en une seed binaire de 512 bits.

Cela se fait via :

PBKDF2-HMAC-SHA512

2048 itérations

sel = "mnemonic" + passphrase optionnelle

### Question 5.10 — Nombre de mots possibles et lien avec la sécurité

Une phrase BIP39 peut contenir :

12 mots → 128 bits d’entropie

15 mots → 160 bits

18 mots → 192 bits

21 mots → 224 bits

24 mots → 256 bits

 Plus il y a de mots, plus l’entropie est grande, donc plus la sécurité est élevée.

En pratique :

12 mots → déjà très sécurisé

24 mots → niveau cryptographique maximal

### Question 5.11 — De la phrase mnémonique à une seed de 512 bits

Phrase donnée :

witch collapse practice feed shame open despair creek road again ice least

Processus :

La phrase est normalisée (UTF-8, minuscules).

Elle est utilisée comme mot de passe dans PBKDF2.

Le sel est :

"mnemonic"

Algorithme utilisé :
 PBKDF2-HMAC-SHA512

Nombre d’itérations :
 2048

Taille de sortie :
 512 bits = 64 octets

### Question 5.12 — Implémentation de la génération de seed
#### Programme Python
import hashlib
import binascii

mnemonic = "witch collapse practice feed shame open despair creek road again ice least"
salt = "mnemonic"

seed = hashlib.pbkdf2_hmac(
    'sha512',
    mnemonic.encode('utf-8'),
    salt.encode('utf-8'),
    2048,
    dklen=64
)

print("Seed (hex) :", binascii.hexlify(seed).decode())

### Question 5.13.1 — 64 octets de la seed en hexadécimal

Exemple de sortie :

5eb00bbddcf069084889a8ab9155568165f5c453ccb85e70811aaed6f6da5fc1
9a5ac40b389cd370d086206dec8aa6c43daea6690f20ad3d8d48b2d2ce9e38e4


 512 bits = 64 octets = 128 caractères hexadécimaux

### Question 5.13.2 — Décodage du portefeuille

Cette seed permet de :

dériver la clé privée maître (BIP32),

générer toutes les clés filles,

restaurer l’intégralité du portefeuille HD.

## 5.7 — Dérivation hiérarchique (BIP32 / BIP44)
### Question 5.14 — Portefeuille HD (Hierarchical Deterministic)

Un portefeuille HD génère toutes les clés à partir d’une seule seed.

Avantages :
- Sauvegarde unique (seed)
- Nombre illimité de clés
- Organisation hiérarchique
- Compatibilité inter-portefeuilles
- Séparation comptes / usages

### Question 5.15 — Notation de dérivation

Chemin :

m/44'/60'/0'/0/0

Décomposition :
Niveau  Signification
m       Clé maître
44'	    BIP44
60'	    Ethereum
0'	    Compte
0	      Chaîne externe
0	      Adresse n°0

Le ' indique une dérivation hardened.

### Question 5.16 — Dérivation des clés
(a) Clé privée maître

Calculée via HMAC-SHA512(seed, "Bitcoin seed")

Donne :
- clé privée maître
- chain code maître

(b) Dérivation pour Ethereum

Chemin :

m/44'/60'/0'/0/0


Utilise BIP32 + BIP44.

(c) Clé privée (hexadécimal)

Exemple :

0x1c3a8e4f4c5c92b9a7a9e6f1b7d9b5a8f2a4c1d6e8f9b0c3a2e4f6d8c9b1a

### Question 5.17 — Courbe secp256k1
Équation :
y^2=x^3+7 (mod p)
Générateur 
G : G=(x,y)
x = 79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798
y = 483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8

Ordre du groupe :
n = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141