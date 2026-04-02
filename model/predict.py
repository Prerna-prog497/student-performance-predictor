import sys
import pickle

# Load model
with open("model/model.pkl", "rb") as f:
    model = pickle.load(f)

hours = float(sys.argv[1])
attendance = float(sys.argv[2])

prediction = model.predict([[hours, attendance]])

print(prediction[0])