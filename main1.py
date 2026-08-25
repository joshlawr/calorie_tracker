class food:
    """Represents a single food item and its nutrition per 100g."""
    def __init__(self, name: object, calories_per_100g: object, protein: object, carbs: object, fat: object) -> None:
        self.name = name
        self.calories_per_100g = calories_per_100g
        self.protein = protein
        self.carbs = carbs
        self.fat = fat

# Create some sample Food objects to populate the app's food database
egg = food( "egg", 68, 5.5, 0.5, 4.7)
banana = food( "banana", 104, 0.9, 25.1, 0.3)
protein_shake = food( "protein shake", 116, 24, 1.3, 1.4)
mass_gainer = food( "mass gainer", 245, 20.6, 29.1, 3.9)
mince_beef = food( "minced beef", 167, 99, 0, 47)
chicken_breast = food( "chicken breast", 104, 0.9, 25.1, 0.3)
avacado = food( "avacado", 167, 0.9, 25.1, 0.3)
fruitnut_mix  = food( "fruit n nut mix", 104, 0.9, 25.1, 0.3)

# All available foods, stored in one list so we can search through them
food_list = [egg, banana, protein_shake, mass_gainer, mince_beef, chicken_breast, avacado, fruitnut_mix]

def find_food_by_name(name):
    """Search food_list for a Food object matching the given name.
       Returns the Food object if found, otherwise returns None."""
    for item in food_list:
        if name == item.name:
            return (item)     # If the loop finishes without finding a match, Python returns None automatically

# print("script started")
# result = (find_food_by_name("banana"))
# print(result)
# #print (banana.fat)

# LOGGING A FOOD ENTRY
class LogEntry:
    """Represents one logged instance of eating a food: which food,
       how much (in grams), and on what date."""
    def __init__(self, food, quantity_grams, date):
        self.food = food
        self.quantity_grams = quantity_grams
        self.date = date

# RECIPES
class RecipeItem:
    """Similar to LogEntry, but for a recipe's ingredient list —
      pairs a Food with a quantity, no date needed."""
    def __init__(self, food, quantity_grams):
        self.food = food
        self.quantity_grams = quantity_grams

class Recipe:
    """A named collection of ingredients (RecipeItems) that together
       make a given number of servings."""
    def __init__(self, name, ingredients, servings):
        self.name = name
        self.ingredients = ingredients
        self.servings = servings

egg_item = RecipeItem(egg, 100)   # 100g of egg
milk_item = RecipeItem(avacado, 50)   # pick another food you have, 50g
omelette = Recipe("Omelette", [egg_item, milk_item], 2)

recipe_list = [omelette]

def find_recipe_by_name(name):
    """Search recipe_list for a Recipe object matching the given name.
    """
    for item in recipe_list:
        if name == item.name:
            return item

print(find_recipe_by_name("Omelette"))
#
# print(omelette.name)
# print(omelette.servings)
# print(omelette.ingredients)

# test_entry = LogEntry(banana, 150, "2026-07-27")
# print(test_entry.food.name)
# print(test_entry.quantity_grams)

def calculate_calories (log_entry):
    """Given a LogEntry (or anything with .food and .quantity_grams),
        calculate calories based on quantity eaten, scaled from
        the food's calories-per-100g value."""
    if isinstance(log_entry.food, food):
        per_gram = log_entry.food.calories_per_100g / 100
        total = per_gram * log_entry.quantity_grams
        return total
    elif isinstance(log_entry.food, Recipe):
        return calculate_calories_per_serving(log_entry.food)

#Sum the calories of every ingredient in a recipe to get the total calories for the whole recipe
def calculate_recipe_calories(recipe):
    """Sum the calories of every ingredient in a recipe to get
      the total calories for the whole recipe."""
    total=0
    for item in recipe.ingredients:
        calories = calculate_calories(item)
        total = total + calories
    return total

def calculate_calories_per_serving(recipe):
    """Divide a recipe's total calories by its number of servings
       to get the calories in a single serving."""
    total = calculate_recipe_calories(recipe)
    return total / recipe.servings

per_serving = calculate_calories_per_serving(omelette)
print(per_serving)

recipe_log_entry = LogEntry(omelette, 1, "2026-08-10")  # "1" here represents 1 serving, not grams
result = calculate_calories(recipe_log_entry)
print("recipe log entry calories:", result)

# result = calculate_calories(test_entry)
# print(result)

test_entry1 = LogEntry(egg, 62, "2026-07-27")
test_entry2 = LogEntry(mince_beef, 500, "2026-07-27")
test_entry3 = LogEntry(avacado, 150, "2026-07-27")

todays_log = [test_entry1, test_entry2, test_entry3]

def total_calories_for_day (log_list):
    """Given a list of LogEntry objects, sum up the calories
       across all of them to get a day's total."""
    total = 0
    for item in log_list:
        calories = calculate_calories(item)
        total = total + calories
        # print(calories)
    return total

# recipe_total = calculate_recipe_calories(omelette)
# print(recipe_total)

day_total = total_calories_for_day(todays_log)
print("day total calories", day_total)

# Make it interactive (basic terminal input)

food_name = input("enter food name")
while food_name != "quit":
    log_type = input("log a food or a recipe? ")

    if log_type == "food":
        found_food = find_food_by_name(food_name)
        quantity = float(input("input quantity in grams"))
        if found_food:
            new_entry = LogEntry(found_food, quantity, "2026-08-03")
            todays_log.append(new_entry)
            current_total = total_calories_for_day(todays_log)
            print(current_total)
        else:
            print("no food found")

    elif log_type == "recipe":
        found_recipe = find_recipe_by_name(food_name)
        servings_eaten = float(input("how many servings?"))
        if found_recipe:
            new_entry = LogEntry(found_recipe, servings_eaten, "2026-08-03")
            todays_log.append(new_entry)
            current_total = total_calories_for_day(todays_log)
            print(current_total)
        else:
            print("no recipe found")


    #quantity = float(input("input quantity"))
    print("you entered:", food_name, quantity)
    food_name= input("enter food name")

for entry in todays_log:
    print("logged", entry.food.name, entry.quantity_grams)

for entry in todays_log:
    print(type(entry))


