def final_price(price, discount_percent):
    if price < 0 or not (0 <= discount_percent <= 100):
        raise ValueError("Некоректні дані")
    discount = price * discount_percent / 100
    return price - discount


def main():
    price = float(input())
    discount_percent = float(input())
    total = final_price(price, discount_percent)
    print(f"До сплати: {total:.2f}")


if __name__ == "__main__":
    main()
