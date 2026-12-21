# Lists of 10 European countries and their matching capitals
countries = [
    "France", "Germany", "Italy", "Spain", "Portugal",
    "Netherlands", "Belgium", "Austria", "Sweden", "Greece"]
capitals = [
    "Paris", "Berlin", "Rome", "Madrid", "Lisbon",
    "Amsterdam", "Brussels", "Vienna", "Stockholm", "Athens"]

score = 0  # Track how many answers match
question_number = 1  # Track current question

# Loop through all 10 questions by index
for i in range(10):
    country = countries[i]  #country name
    capital = capitals[i]  # Expected capital for that country

    
    if i == 0:
        answer = input("What is the capital of France?").strip().lower()
    else:
        answer = input("What is the capital of " + country + "?").strip().lower()

    
    if answer == capital.lower():
        print("Your answer is correct.")
        score = score + 1
    else:
        print("Your answer is incorrect. The capital of " + country + " is " + capital + ".")

    question_number = question_number + 1 

# Print the final score after all 10 questions
print("\nFinal Score:", score, "/", len(countries))
