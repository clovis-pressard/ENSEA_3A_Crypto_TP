# =====================================================
#  TP Cryptanalyse Vigenère - Année 2025-2026
#  - Calcul IC (Q3.1)
#  - Longueur de clé (Q3.2)
#  - Analyse fréquentielle et clé (Q3.3)
# =====================================================

from collections import Counter
import string

# -----------------------------------------------------
#  Nettoyage du texte : garder uniquement les lettres
# -----------------------------------------------------
def nettoyer(texte):
    return ''.join(c for c in texte.upper() if c in string.ascii_uppercase)


# -----------------------------------------------------
#  Calcul de l'indice de coïncidence (IC)
# -----------------------------------------------------
def indice_coincidence(texte):
    texte = nettoyer(texte)
    N = len(texte)
    freq = Counter(texte)

    num = sum(n * (n - 1) for n in freq.values())
    den = N * (N - 1)

    return num / den if den > 0 else 0


# -----------------------------------------------------
#  IC moyen pour une clé de longueur k
# -----------------------------------------------------
def ic_moy_pour_k(texte, k):
    texte = nettoyer(texte)
    sous_seq_IC = []

    for pos in range(k):
        sous_seq = texte[pos::k]  # lettres pos, pos+k, pos+2k, ...
        ic = indice_coincidence(sous_seq)
        sous_seq_IC.append(ic)
        print(len(sous_seq), "lettres dans la sous-séquence position", pos, "-> IC =", ic)

    return sum(sous_seq_IC) / k


# -----------------------------------------------------
#  Détection de longueurs de clé candidates (Q3.2)
# -----------------------------------------------------
def trouver_longueur_cle(texte, k_max=20):
    print("=== Analyse IC pour k = 1 ...", k_max, "===")
    meilleurs = []

    for k in range(1, k_max + 1):
        ic_moy = ic_moy_pour_k(texte, k)
        print(f"k = {k:2d}  --> IC moyen = {ic_moy:.5f}")

        # On garde les valeurs qui ressemblent au français (≈ 0.0778)
        if ic_moy > 0.060:
            meilleurs.append((k, ic_moy))

    print("\n--- Longueurs de clé candidates (IC haut) ---")
    for k, icm in meilleurs:
        print(f"k = {k}, IC = {icm:.5f}")

    return meilleurs


# =====================================================
#  Partie Q3.3 : Analyse fréquentielle pour trouver la clé
# =====================================================

# Fréquences des lettres en français (en pourcentage, d'après l'énoncé)
FREQ_FR_PERCENT = {
    'E': 15.87,
    'A': 9.42,
    'I': 8.41,
    'S': 7.90,
    'T': 7.26,
    'N': 7.15,
    'R': 6.46,
    'U': 6.24,
    'L': 5.34,
    'O': 5.14,
    'D': 3.39,
    'M': 3.24,
    'P': 2.86,
    'C': 2.64,
    'V': 2.15,
    'Q': 1.06,
    'G': 1.04,
    'B': 1.02,
    'F': 0.95,
    'J': 0.89,
    'H': 0.77,
    'Z': 0.32,
    'X': 0.30,
    'Y': 0.24,
    'K': 0.0,
    'W': 0.0
}

# Normalisation en probabilités
total_freq = sum(FREQ_FR_PERCENT.values())
FREQ_FR = {ch: val / total_freq for ch, val in FREQ_FR_PERCENT.items()}
ALPHABET = string.ascii_uppercase


def meilleur_decalage_pour_colonne(colonne):
    """
    colonne : chaîne de lettres correspondant à une position de la clé
              (1 lettre tous les k caractères)
    On teste tous les décalages possibles (0..25) et on mesure
    la "distance" (chi²) entre les fréquences du texte décalé
    et celles du français.
    """
    N = len(colonne)
    compte = Counter(colonne)

    meilleur_shift = 0
    meilleur_score = None

    for shift in range(26):
        # Compte des lettres après déchiffrement avec ce shift
        dec_counts = {ch: 0 for ch in ALPHABET}
        for c, n in compte.items():
            idx = (ALPHABET.index(c) - shift) % 26
            p = ALPHABET[idx]
            dec_counts[p] += n

        # Calcul du chi² par rapport aux fréquences françaises
        chi2 = 0.0
        for ch in ALPHABET:
            p_theo = FREQ_FR.get(ch, 0.0)
            exp = p_theo * N         # effectif attendu
            obs = dec_counts[ch]     # effectif observé
            if exp > 0:
                chi2 += (obs - exp) ** 2 / exp

        if (meilleur_score is None) or (chi2 < meilleur_score):
            meilleur_score = chi2
            meilleur_shift = shift

    # La lettre de clé correspond à ce décalage
    cle_lettre = ALPHABET[meilleur_shift]
    return meilleur_shift, cle_lettre, meilleur_score


def trouver_cle(texte, k):
    """
    Détermine la clé de chiffrement Vigenère de longueur k
    en faisant une analyse fréquentielle colonne par colonne.
    """
    texte = nettoyer(texte)
    cles_lettres = []

    print(f"=== Analyse fréquentielle pour k = {k} ===")

    for pos in range(k):
        colonne = texte[pos::k]
        shift, lettre, score = meilleur_decalage_pour_colonne(colonne)
        cles_lettres.append(lettre)
        print(f"Position {pos} : shift = {shift:2d}, lettre = {lettre}, chi² = {score:.2f}")

    cle = ''.join(cles_lettres)
    print("\nClé probable trouvée :", cle)
    return cle


# -----------------------------------------------------
#  Déchiffrement Vigenère (utile pour vérifier)
# -----------------------------------------------------
def vigenere_dechiffrer(texte_chiffre, cle):
    texte = nettoyer(texte_chiffre)
    res = []
    k = len(cle)

    for i, c in enumerate(texte):
        kch = cle[i % k]
        shift = ALPHABET.index(kch)
        idx = (ALPHABET.index(c) - shift) % 26
        res.append(ALPHABET[idx])

    return ''.join(res)


# =====================================================
#  Programme principal
# =====================================================
if __name__ == "__main__":

    texte_chiffre = """
JRDMCQLEGASNAHSHJEVWAVGJSUDWPNUPELWGUAJFZWQRFXVWMWNNIZZWYFKMCML IKWVCQUIQW
GRGHXBYVAXZMRXILQUMGSXIWFWRFGOZWYAWJOQKTBMVVWLVRLVADSMY JIMIJUHSFLM NSHKEVMR
JNAXPZWYIWHEXWVFWZEZSRPWITLWPBYMQCWTBMVDMUSQWVCM EIFKEGM KIPJIT JJEIGTOCJ
ZBLVELWXRJQIVSXVGRLI UVLHXOOJECZMEMKXHFERBSRPAINYMM EWQOVLINDENBAUHAXE
NWPVUMTILMBFW VWMW ZSMTZAWRRQAQFXRFENBDIFTESMKHHULINXVREINB VI IAKEVWVRUISGKXREI
AMLIVFZEVLINMWEQRMREISQWGYWFRINSCGYRINSVJTEZUIPWQYALIEW PA KJCCLENIDCFW HEUSRQW
HETSTNLMEVUI SWPIKAXNLMOVKZBMWADWDYWWCWETRLINKWWAWGEAKEVJIS XGYE USNBARHWV
DIFWPWXTMNSVWFRINSRFGOZW
"""

    texte_nettoye = nettoyer(texte_chiffre)

    # --- Question 3.1 ---
    print("=== Question 3.1 : IC du texte ===")
    ic_total = indice_coincidence(texte_nettoye)
    print("Longueur du texte :", len(texte_nettoye))
    print("Indice de coïncidence =", ic_total, "\n")

    # --- Question 3.2 ---
    print("=== Question 3.2 : Longueur probable de la clé ===")
    trouver_longueur_cle(texte_nettoye, k_max=20)
    print("\n(On choisit k = 7 pour la suite.)\n")

    # --- Question 3.3 ---
    print("=== Question 3.3 : Détermination de la clé (k = 7) ===")
    cle = trouver_cle(texte_nettoye, k=7)

    # Option : affichage d'un bout de texte déchiffré pour vérifier
    texte_dechiffre = vigenere_dechiffrer(texte_chiffre, cle)
    print("\nAperçu du texte déchiffré :")
    print(texte_dechiffre[:532], "...")
