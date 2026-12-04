import json

def incarca_snapshot(cale):
    try:
        with open(cale, 'r', encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return None

def salveaza_snapshot(cale, snapshot):
    with open(cale, 'w', encoding="utf-8") as f:
        json.dump(snapshot, f, ensure_ascii=False)


def adauga_evenimente(cale,evenimente):
    istoric =  incarca_snapshot(cale)
    if istoric is None:
        istoric = []
    istoric.extend(evenimente)
    salveaza_snapshot(cale,istoric)
