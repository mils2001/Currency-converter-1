import requests

def convert_currency(from_currency, to_currency, amount):
    url = f"https://open.er-api.com/v6/latest/{from_currency}"
    
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()

        if data["result"] == "success":
            rates = data["rates"]
            if to_currency in rates:
                rate = rates[to_currency]
                return amount * rate
            else:
                print("Invalid target currency.")
                return None
        else:
            print("API error.")
            return None

    except requests.exceptions.RequestException as e:
        print("Network error:", e)
        return None


# 👇 THIS PART WAS PROBABLY REMOVED — WE NEED IT

print("=== Currency Converter ===")

from_currency = input("From Currency (e.g. USD): ").upper()
to_currency = input("To Currency (e.g. KES): ").upper()
amount = float(input("Amount: "))

result = convert_currency(from_currency, to_currency, amount)

if result:
    print(f"\n{amount} {from_currency} = {result:.2f} {to_currency}")
else:
    print("Conversion failed.")
