def calculate_nutriscore(calories: float, sugar: float, saturated_fat: float, sodium: float, fruit_veg_percent: float, fiber: float, protein: float) -> str:
    """
    A simplified custom NutriScore algorithm.
    Lower points = Better score.
    """
    # Negative points (bad nutrients)
    points_a = 0
    if calories > 335: points_a += 1
    if calories > 670: points_a += 1
    
    if sugar > 4.5: points_a += 1
    if sugar > 9: points_a += 1
    
    if saturated_fat > 1: points_a += 1
    if saturated_fat > 2: points_a += 1
    
    if sodium > 90: points_a += 1
    if sodium > 180: points_a += 1

    # Positive points (good nutrients)
    points_c = 0
    if fruit_veg_percent > 40: points_c += 1
    if fiber > 0.9: points_c += 1
    if protein > 1.6: points_c += 1

    final_score = points_a - points_c

    if final_score <= -1:
        return "A"
    elif final_score <= 2:
        return "B"
    elif final_score <= 10:
        return "C"
    elif final_score <= 18:
        return "D"
    else:
        return "E"

def calculate_health_score(nutriscore: str) -> float:
    scores = {"A": 95.0, "B": 80.0, "C": 60.0, "D": 40.0, "E": 20.0}
    return scores.get(nutriscore, 50.0)

def evaluate_food_safety(ingredients: str) -> str:
    """Detects harmful ingredients."""
    harmful = ["msg", "high fructose corn syrup", "artificial color", "sodium benzoate", "trans fat"]
    ingredients_lower = ingredients.lower()
    
    found_harmful = [item for item in harmful if item in ingredients_lower]
    
    if len(found_harmful) == 0:
        return "Safe"
    elif len(found_harmful) <= 2:
        return "Moderately Safe"
    else:
        return "Unsafe"
