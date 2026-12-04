def comparare_zile(vechi,nou):
    set_vechi = set(vechi)
    set_nou = set(nou)

    unfollow = set_vechi - set_nou
    follow = set_nou - set_vechi

    return unfollow, follow, modificate(vechi, nou)

def modificate(vechi,nou):
    schimbat = []  
    for i in vechi:
        if i in nou and vechi[i]!=nou[i]:
            schimbat.append((i, vechi[i], nou[i]))
    return schimbat