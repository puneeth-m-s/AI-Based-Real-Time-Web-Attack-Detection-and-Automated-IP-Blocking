import random

def mutate_attack(attack):
    mutations = [
        attack.upper(),
        attack.lower(),
        attack.replace(" ", "/**/"),
        attack.replace("script", "ScRiPt"),
        attack.replace("=", "%3D"),
        attack.replace(" ", "%20")
    ]
    return random.choice(mutations)

generated_attacks = []

with open("attacks.txt", "r") as f:
    attacks = f.readlines()

for attack in attacks:
    attack = attack.strip()
    for _ in range(5):
        generated_attacks.append(mutate_attack(attack))

with open("generated_attacks.txt", "w") as f:
    for g in generated_attacks:
        f.write(g + "\n")

print("Generated attack payloads saved.")
