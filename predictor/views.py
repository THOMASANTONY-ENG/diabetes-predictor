import os
import pickle
import numpy as np
from django.shortcuts import render

# Get the current app folder
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Path to trained model
model_path = os.path.join(BASE_DIR, "trained_model.pkl")

# Load the model safely
if os.path.exists(model_path):
    model = pickle.load(open(model_path, "rb"))
else:
    model = None
    print(f"Warning: Model file not found at {model_path}")
from django.shortcuts import render
from .models import Patient
import numpy as np
import pickle
import os

# Load the trained model
model_path = os.path.join(os.path.dirname(__file__), "trained_model.pkl")
model = None
if os.path.exists(model_path):
    with open(model_path, "rb") as f:
        model = pickle.load(f)


def predict_diabetes(request):
    if request.method == "POST":
        if not model:
            return render(request, "result.html", {"error": "Model file not loaded."})

        try:
            # Collect input features as floats
            pregnancies = float(request.POST.get('Pregnancies', 0))
            glucose = float(request.POST.get('Glucose', 0))
            blood_pressure = float(request.POST.get('BloodPressure', 0))
            skin_thickness = float(request.POST.get('SkinThickness', 0))
            insulin = float(request.POST.get('Insulin', 0))
            bmi = float(request.POST.get('BMI', 0))
            dpf = float(request.POST.get('DiabetesPedigreeFunction', 0))
            age = float(request.POST.get('Age', 0))

            features = [pregnancies, glucose, blood_pressure, skin_thickness, insulin, bmi, dpf, age]
            final_features = np.array([features])

            # Make prediction
            prob = model.predict_proba(final_features)[0]
            probabilities = {
                "Non_Diabetic": round(prob[0]*100, 2),
                "Diabetic": round(prob[1]*100, 2)
            }
            prediction = "Diabetic" if prob[1] > 0.5 else "Non-Diabetic"

            # ---- Save only the fields in your model ----
            patient = Patient(
                pregnancies=int(round(pregnancies)),
                glucose=int(round(glucose)),
                blood_pressure=int(round(blood_pressure)),
                bmi=bmi,
                age=int(round(age)),
                result=prediction
            )
            patient.save()

            context = {"prediction": prediction, "probabilities": probabilities}
            return render(request, "result.html", context)

        except Exception as e:
            return render(request, "result.html", {"error": f"Error in prediction: {str(e)}"})

    return render(request, "predict.html")