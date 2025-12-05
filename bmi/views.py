from django.shortcuts import render

def calculator(request):
    bmi = None
    category = None

    if request.method == "POST":
        try:
            weight = float(request.POST.get("weight"))
            height = float(request.POST.get("height")) / 100  # convert cm to meters
            bmi = round(weight / (height ** 2), 2)

            if bmi < 18.5:
                category = "Underweight"
            elif bmi < 25:
                category = "Normal weight"
            elif bmi < 30:
                category = "Overweight"
            else:
                category = "Obesity"
        except (ValueError, TypeError):
            bmi = "Invalid input"

    return render(request, "bmi/calculator.html", {"bmi": bmi, "category": category})
