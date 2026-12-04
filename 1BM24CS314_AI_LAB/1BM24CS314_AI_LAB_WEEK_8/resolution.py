
# First Order Logic - Resolution

# Initial CNF Clauses
clauses = [
    ("C1", "~Food(x) OR Likes(John,x)"),
    ("C2", "Food(Apple)"),
    ("C3", "Food(Vegetables)"),
    ("C4", "~Eats(y,z) OR Killed(y) OR Food(z)"),
    ("C5", "Eats(Anil,Peanuts)"),
    ("C6", "Alive(Anil)"),
    ("C7", "~Alive(x) OR ~Killed(x)"),
    ("C8", "~Killed(x) OR Alive(x)"),
]

# Negation of goal
clauses.append(("C9", "~Likes(John,Peanuts)"))

print("INITIAL CLAUSES:")
for name, clause in clauses:
    print(name, ":", clause)

print("\nRESOLUTION STEPS")

# Step 1: Resolve C1 and C9
print("\nIteration 1:")
print("C1: ~Food(x) OR Likes(John,x)")
print("C9: ~Likes(John,Peanuts)")
print("Unification: x = Peanuts")
print("Resolvent: ~Food(Peanuts)")

# Step 2: Resolve food rule with eating fact
print("\nIteration 2:")
print("C4: ~Eats(y,z) OR Killed(y) OR Food(z)")
print("C5: Eats(Anil,Peanuts)")
print("Unification: y=Anil, z=Peanuts")
print("Resolvent: Killed(Anil) OR Food(Peanuts)")

# Step 3: Resolve alive and not killed
print("\nIteration 3:")
print("C7: ~Alive(x) OR ~Killed(x)")
print("C6: Alive(Anil)")
print("Unification: x=Anil")
print("Resolvent: ~Killed(Anil)")

# Step 4: Resolve clauses to get Food(Peanuts)
print("\nIteration 4:")
print("Killed(Anil) OR Food(Peanuts)")
print("~Killed(Anil)")
print("Resolvent: Food(Peanuts)")

# Step 5: Resolve with negated goal result
print("\nIteration 5:")
print("~Food(Peanuts)")
print("Food(Peanuts)")
print("Resolvent: EMPTY CLAUSE (NIL)")

print("\nCONTRADICTION FOUND!")
print("Therefore, Likes(John,Peanuts) is PROVED.")
    