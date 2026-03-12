# Energy Tariff Tracker
# Step 1: Flat-rate tariff calculation (TOU will be added later)

DAYS_PER_MONTH = 30


def get_positive_float(prompt):
    while True:
        raw = input(prompt).strip()
        try:
            value = float(raw)
            if value < 0:
                print("Please enter a non-negative number.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a number.")


def get_nonempty_string(prompt):
    while True:
        text = input(prompt).strip()
        if text:
            return text
        print("Input cannot be empty.")


def main():
    print("=== Energy Tariff Tracker ===")
    print("Flat-rate tariff calculation\n")

    flat_price = get_positive_float("Flat price (cents per kWh): ")

    appliances = []
    print("\nAdd appliances (type 'done' to finish).\n")

    while True:
        name = input("Appliance name (or 'done'): ").strip()
        if name.lower() == "done":
            break
        if not name:
            print("Name cannot be empty.")
            continue

        power_w = get_positive_float("Power (W): ")
        hours_per_day = get_positive_float("Hours used per day: ")

        appliances.append((name, power_w, hours_per_day))
        print("Added.\n")

    if not appliances:
        print("No appliances entered. Exiting.")
        return

    total_monthly_cost = 0.0

    print("\n=== Results (Flat-rate) ===")
    for name, power_w, hours_per_day in appliances:
        daily_kwh = (power_w / 1000.0) * hours_per_day
        monthly_cost = (daily_kwh * flat_price * DAYS_PER_MONTH) / 100.0  # cents -> dollars
        total_monthly_cost += monthly_cost

        print(f"- {name}: {daily_kwh:.2f} kWh/day | ${monthly_cost:.2f}/month")

    print("\n--- Total ---")
    print(f"Total monthly cost (Flat): ${total_monthly_cost:.2f}")


if __name__ == "__main__":
    main()
