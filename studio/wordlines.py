def load(path, sub):
    """sub: {(line, idx): display} ; display '' hides the word."""
    L = []
    for li, row in enumerate(open(path).read().strip().split("\n")):
        line = []
        for wi, w in enumerate(row.split("|")):
            t, a, b = w.rsplit(" ", 2)
            d = sub.get((li, wi), t)
            d = {"Dye-nuh-mo": "Dynamo", "A.I.": "AI"}.get(d, d)
            line.append((d, float(a), float(b)))
        L.append(line)
    return L
