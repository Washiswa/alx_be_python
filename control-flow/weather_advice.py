# 0. Weather Recommendation Program

current_weather_condition = input("Enter the current weather condition (sunny/rainy/cold): ").strip().lower()
if current_weather_condition == "sunny":
    print("It's a sunny day! Don't forget your sunglasses and sunscreen.")
elif current_weather_condition == "rainy":
    print("It's rainy outside! Make sure to carry an umbrella and wear waterproof shoes.")
elif current_weather_condition == "cold":
    print("It's cold today! Wear a warm coat, scarf, and gloves to stay comfortable.")
else:
    print("Weather condition not recognized. Please enter 'sunny', 'rainy', or 'cold'.")
    
