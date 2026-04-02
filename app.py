import subprocess

hours = input("Enter study hours: ")
attendance = input("Enter attendance: ")

result = subprocess.run(
    ["python", "model/predict.py", hours, attendance],
    capture_output=True,
    text=True
)

print("Predicted Marks:", round(float(result.stdout), 2))