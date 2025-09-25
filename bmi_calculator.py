# bmi_calculator.py

def classify_bmi(bmi: float) -> str:
    # NHS categories (simplified)
    if bmi < 18.5:
        return "Underweight"
    if bmi < 25:
        return "Healthy weight"
    if bmi < 30:
        return "Overweight"
    return "Obese"

def main() -> None:
    try:
        weight = float(input("Enter your weight (kg): ").strip())
        height = float(input("Enter your height (m): ").strip())
        if height <= 0 or weight <= 0:
            raise ValueError
    except ValueError:
        print("Please enter positive numeric values for weight and height.")
        return

    bmi = weight / (height ** 2)
    print(f"BMI: {bmi:.1f} — {classify_bmi(bmi)}")

if __name__ == "__main__":
    main()
