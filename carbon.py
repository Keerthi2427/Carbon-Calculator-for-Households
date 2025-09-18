def calculate_carbon_footprint():
    print(" Carbon Calculator for Households ")

    try:

        electricity = float(input("Enter your monthly electricity usage in kWh (e.g., 300): "))
        car_km = float(input("Enter your weekly car travel distance in km (e.g., 150): "))
        meat_meals = float(input("Enter number of meat meals you eat per week (e.g., 7): "))

        electricity_factor = 0.92
        car_factor = 0.21
        meat_factor = 7

        annual_electricity_emission = electricity * 12 * electricity_factor
        annual_car_emission = car_km * 52 * car_factor
        annual_meat_emission = meat_meals * 52 * meat_factor

        total_emission = annual_electricity_emission + annual_car_emission + annual_meat_emission

        print("\n Estimated Annual Carbon Footprint:")
        print(f" From electricity: {annual_electricity_emission:.2f} kg CO₂")
        print(f" From car travel: {annual_car_emission:.2f} kg CO₂")
        print(f" From meat consumption: {annual_meat_emission:.2f} kg CO₂")
        print(f"\n total CO₂ emissions: {total_emission:.2f} kg/year")

        if total_emission > 8000:
            print(" Consider reducing car travel and switching to more efficient appliances.")
        elif total_emission > 5000:
            print("You're doing okay. Try using public transport or eating more plant-based meals.")
        else:
            print(" Great job! You're living sustainably.")

    except ValueError:
        print("Please enter valid numeric inputs.")
calculate_carbon_footprint()