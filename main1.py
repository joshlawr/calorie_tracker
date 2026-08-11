class food:
    def __init__(self, name: object, calories_per_100g: object, protein: object, carbs: object, fat: object) -> None:
        self.name = name
        self.calories_per_100g = calories_per_100g
        self.protein = protein
        self.carbs = carbs
        self.fat = fat

#creating class for different foods
egg = food( "egg", 68, 5.5, 0.5, 4.7)
banana = food( "banana", 104, 0.9, 25.1, 0.3)
protein_shake = food( "protein shake", 116, 24, 1.3, 1.4)
mass_gainer = food( "mass gainer", 245, 20.6, 29.1, 3.9)
mince_beef = food( "minced beef", 167, 99, 0, 47)
chicken_breast = food( "chicken breast", 104, 0.9, 25.1, 0.3)
avacado = food( "avacado", 167, 0.9, 25.1, 0.3)
fruitnut_mix  = food( "fruit n nut mix", 104, 0.9, 25.1, 0.3)

food_list = [egg, banana, protein_shake, mass_gainer, mince_beef, chicken_breast, avacado, fruitnut_mix]
def find_food_by_name(name):
    for item in food_list:
        if name == item.name:
            return (item)
print("script started")
result = (find_food_by_name("banana"))
print(result)
#print (banana.fat)

class LogEntry:
    def __init__(self, food, quantity_grams, date):
        self.food = food
        self.quantity_grams = quantity_grams
        self.date = date

test_entry = LogEntry(banana, 150, "2026-07-27")
print(test_entry.food.name)
print(test_entry.quantity_grams)

def calculate_calories (log_entry):
    per_gram = log_entry.food.calories_per_100g / 100
    total = per_gram * log_entry.quantity_grams
    return total

result = calculate_calories(test_entry)
print(result)

test_entry1 = LogEntry(egg, 62, "2026-07-27")
test_entry2 = LogEntry(mince_beef, 500, "2026-07-27")
test_entry3 = LogEntry(avacado, 150, "2026-07-27")

todays_log = [test_entry1, test_entry2, test_entry3]

def total_calories_for_day (log_list):
    total = 0
    for item in log_list:
        calories = calculate_calories(item)
        total = total + calories
        print(calories)
    return total

day_total = total_calories_for_day(todays_log)
print(day_total)

# Make it interactive (basic terminal input)

food_name= input("enter food name")
print(food_name)
while food_name != "quit": #while loop that runs until i enter 'quit'
    found_food = find_food_by_name(food_name) #allows function to be recognised as
    #print(found_food)
    quantity = float(input("input quantity"))
    if found_food:
        new_entry = LogEntry(found_food, quantity, "2026-08-03")
        todays_log.append(new_entry)
        current_total = total_calories_for_day(todays_log)
        print(current_total)
        #print(todays_log)
    else:
        print("no food found")
    #quantity = float(input("input quantity"))
    print("you entered:", food_name, quantity)
    food_name= input("enter food name")

for entry in todays_log:
    print(entry.food.name, entry.quantity_grams)

for entry in todays_log:
    print(type(entry))



