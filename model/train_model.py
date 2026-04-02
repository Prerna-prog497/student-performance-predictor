from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

model.fit(X_train, y_train)

# Evaluate
y_pred = model.predict(X_test)
error = mean_absolute_error(y_test, y_pred)

print("Model trained successfully!")
print("Mean Absolute Error:", error)