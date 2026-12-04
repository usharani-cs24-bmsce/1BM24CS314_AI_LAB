
# First Order Logic - Forward Chaining

# Initial Knowledge Base
facts = {
    "Owns(A,T1)",
    "Missile(T1)",
    "American(Robert)",
    "Enemy(A,America)"
}

# Forward Chaining Rules
rules = [
    ("Missile(T1)", "Weapon(T1)",
     "Rule 1: Missiles are weapons"),

    ("Missile(T1) & Owns(A,T1)",
     "Sells(Robert,T1,A)",
     "Rule 2: Robert sold missiles to A"),

    ("Enemy(A,America)", "Hostile(A)",
     "Rule 3: Enemy is hostile"),

    ("American(Robert) & Weapon(T1) & "
     "Sells(Robert,T1,A) & Hostile(A)",
     "Criminal(Robert)",
     "Rule 4: Crime rule")
]

# Forward Chaining Algorithm
iteration = 1

while True:
    new_facts = set()

    print(f"\nIteration {iteration}")

    for conditions, result, rule_name in rules:
        required = conditions.split(" & ")

        if all(fact in facts for fact in required):
            if result not in facts:
                new_facts.add(result)
                print(f"Applied: {rule_name}")
                print(f"Derived: {result}")

    if not new_facts:
        print("No new facts generated.")
        break

    facts.update(new_facts)
    iteration += 1

# Final Result
print("\nFinal Knowledge Base:")
for fact in sorted(facts):
    print(fact)

if "Criminal(Robert)" in facts:
    print("\nGoal Proved: Robert is Criminal!")
else:
    print("\nGoal Not Proved")
