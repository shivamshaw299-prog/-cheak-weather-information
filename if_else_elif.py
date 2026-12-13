# cheak weather information

weather = input("Enter weather: ").lower()

if weather == "hot":
    print("It is a hot day. Drink plenty of water.")

elif weather == "cold":
    print("It is a cold day. Wear warm clothes.")

elif weather == "rainy":
    print("It is raining. Take an umbrella.")

elif weather == "sunny":
    print("It is sunny. Wear sunglasses.")

elif weather == "cloudy":
    print("The sky is cloudy. It may rain.")

elif weather == "windy":
    print("It is windy. Be careful outside.")

elif weather == "snowy":
    print("It is snowing. Stay warm.")

elif weather == "stormy":
    print("There is a storm. Stay indoors.")

elif weather == "foggy":
    print("It is foggy. Drive carefully.")

elif weather == "humid":
    print("The weather is humid. Stay hydrated.")

else:
    print("Invalid weather condition.")
