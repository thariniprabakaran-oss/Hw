temp = int(input("Enter the temperature in °C: "))

if temp < 10:
    print("Wear a heavy jacket, scarf, and gloves.")
elif temp < 20:
    print("Wear a sweater or light jacket.")
elif temp < 30:
    print("Wear a t-shirt and jeans.")
else:
    print("Wear shorts and a light t-shirt.")