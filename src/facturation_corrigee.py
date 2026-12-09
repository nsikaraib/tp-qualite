# Version CORRIGÉE mais NON refactorée : les bugs sont réparés, le code reste moche.
# Point de départ du TP 2 (refactoring).


def calcul_facture(l, t, c=None):
    if not l:
        raise ValueError("facture vide")
    s = 0
    for x in l:
        if x[1] < 0 or x[2] <= 0:
            raise ValueError("ligne invalide")
        s = s + x[1] * x[2]
    if s >= 100:
        if s >= 500:
            s = s * 0.90
        else:
            s = s * 0.95
    if t == "pro":
        s = s * 0.92
    elif t == "fidele":
        s = s * 0.97
    elif t == "standard":
        s = s
    else:
        raise ValueError("type client inconnu")
    if c == "SOLDES":
        s = s * 0.85
    elif c == "BIENVENUE":
        s = max(0.0, s - 10)
    elif c is not None:
        raise ValueError("code promo inconnu")
    if s < 50:
        s = s + 5.9
    s = s * 1.2
    return round(s, 2)


def resume_facture(l, t, c=None):
    s = 0
    for x in l:
        s = s + x[1] * x[2]
    r = 0
    if s >= 100:
        if s >= 500:
            r = 10
        else:
            r = 5
    return ("Sous-total: " + str(s) + " EUR, remise volume: " + str(r)
            + "%, total TTC: " + str(calcul_facture(l, t, c)) + " EUR")
