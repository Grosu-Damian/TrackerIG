import storage
import os

snapshot_test = {"101": "ana", "102": "matei_ă", "103": "ion.pop"}

evenimente_1 = [
    {"data": "2026-12-04", "user_id": "101", "username": "ana", "tip": "FOLLOW"},
    {"data": "2026-12-04", "user_id": "104", "username": "elena", "tip": "UNFOLLOW"},
]

evenimente_2 = [
    {"data": "2026-12-05", "user_id": "103", "username": "ion.pop", "tip": "RENAME", "username_vechi": "ion_p"},
]
#test1
storage.salveaza_snapshot('test_snapshot.json',snapshot_test)
verif = storage.incarca_snapshot('test_snapshot.json')
assert verif == snapshot_test
print("Testul 1 e trecut")

#test2
try:
    os.remove('test_istoric.json')
except FileNotFoundError:
    pass
storage.adauga_evenimente('test_istoric.json', evenimente_1) 
storage.adauga_evenimente('test_istoric.json', evenimente_2) 
istoric = storage.incarca_snapshot('test_istoric.json')
assert istoric == evenimente_1 + evenimente_2

print('Testul 2 e trecut.')

