import collector,storage,diff,datetime

CALE_SNAPSHOT = 'data/snapshot.json'
CALE_ISTORIC = 'data/istoric.json'

def construire_evenimente(unfollow,follow,redenumiri,noi,vechi):
    azi = datetime.date.today().isoformat()
    evenimente = []

    for user_id in follow:
        evenimente.append({'data':azi, 'user_id':user_id, 'username':noi[user_id], 'tip': "FOLLOW"})
    for user_id in unfollow:
        evenimente.append({'data':azi, 'user_id':user_id, 'username':vechi[user_id], 'tip': "UNFOLLOW"})
    for user_id,nume_vechi,nume_nou in redenumiri:
        evenimente.append({'data':azi, 'user_id':user_id, 'username':nume_nou, 'username_vechi':nume_vechi, 'tip': "RENAME"})

    return evenimente

    


def ruleaza():
    noi = collector.colecteaza()
    vechi = storage.incarca_snapshot(CALE_SNAPSHOT)

    if vechi is None:
        storage.salveaza_snapshot(CALE_SNAPSHOT,noi)
        print(f'Prima rulare: am salvat {len(noi)} urmaritori')
        return

    unfollow,follow,redenumiri = diff.comparare_zile(vechi,noi)
    evenimente = construire_evenimente(unfollow,follow,redenumiri,noi,vechi)
    
    if evenimente:
        storage.adauga_evenimente(CALE_ISTORIC,evenimente)
    print(f'Azi {len(follow)} follow, {len(unfollow)} unfollow, {len(redenumiri)} schimbari de nume.')

    storage.salveaza_snapshot(CALE_SNAPSHOT,noi)


ruleaza()