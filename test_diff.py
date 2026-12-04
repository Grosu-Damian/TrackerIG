import diff

vechi = {"ufwe": "maria", "dawd": "matei", "cawd": "ana", "awd": "ion"}
nou = {"gsef": "elena", "hjkl": "andrei", "cawd": "anaa", "awd": "ion"}

unfollow,follow,nume_schimbate = diff.comparare_zile(vechi, nou) 

assert unfollow == {'ufwe', 'dawd'}
assert follow == {'gsef', 'hjkl'}
assert nume_schimbate == [('cawd','ana','anaa')]

print("Unfollow:", unfollow)
print("Follow:", follow)
print("Nume schimbate(vechi/nou):", nume_schimbate)