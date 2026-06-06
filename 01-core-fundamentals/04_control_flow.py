"""
04 — Control flow: if/else, for, while

Run: python3 04_control_flow.py
"""

score = 78

# --- if / elif / else ---
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "F"

print(f"Score {score} → Grade {grade}")

# --- for loop over a range ---
print("\nMultiplication table for 9 (like your table.py):")
for i in range(1, 11):
    print(f"9 x {i} = {9 * i}")

# --- for loop over a list ---
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print("Fruit:", fruit)

# --- while loop ---
count = 3
print("\nCountdown:")
while count > 0:
    print(count)
    count -= 1
print("Go!")

# --- break and continue ---
print("\nSkip even numbers 1-10:")
for n in range(1, 11):
    if n % 2 == 0:
        continue
    if n > 7:
        break
    print(n)

# --- match (Python 3.10+) — like switch ---
command = "start"
match command:
    case "start":
        print("\nEngine started")
    case "stop":
        print("Engine stopped")
    case _:
        print("Unknown command")
