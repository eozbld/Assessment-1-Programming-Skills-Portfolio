names = ["Jake", "Zac", "Ian", "Ron", "Sam", "Dave"]
search_term = input("Enter a name:").strip().lower()

found = False
for name in names:
    if name.lower() == search_term:
        found = True
        break

if found:
    print("Found")
else:
    print("Not found")