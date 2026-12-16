import json
import requests

def dish_fetch(num):
    url = f"https://api-colombia.com/api/v1/TypicalDish/{num}"
    response = requests.get(url)
    dish = json.loads(response.content)
    print(dish)

def main():
    num = int(input("Por favor, ingrese el número del plato: "))
    plato = dish_fetch(num)
    print(plato)
    

if __name__ == "__main__":
    main()
