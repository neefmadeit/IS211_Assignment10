import sqlite3

conn = sqlite3.connect("pets.db")
cur = conn.cursor()

while True:
    person_id = input("Enter a person ID (-1 to quit): ")

    if person_id == "-1":
        break

    cur.execute(
        "SELECT first_name, last_name, age FROM person WHERE id = ?",
        (person_id,)
    )
    person = cur.fetchone()

    if not person:
        print("Error: No person found with that ID.\n")
        continue

    first_name, last_name, age = person
    print(f"\n{first_name} {last_name}, {age} years old")

    cur.execute("""
        SELECT pet.name, pet.breed, pet.age, pet.dead
        FROM pet
        JOIN person_pet ON pet.id = person_pet.pet_id
        WHERE person_pet.person_id = ?
    """, (person_id,))

    pets = cur.fetchall()

    for name, breed, pet_age, dead in pets:
        status = "has passed away" if dead else "is alive"
        print(f"- Owned {name}, a {breed}, {pet_age} years old, {status}")

    print()

conn.close()