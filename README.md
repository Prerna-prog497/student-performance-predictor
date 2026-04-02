This project predicts student marks based on study hours and attendance using Machine Learning.

##  Features

* Predict student performance using ML model
* Uses Linear Regression algorithm
* Separate training and prediction modules
* Command-line interface for easy testing

##  Tech Stack

* Python
* scikit-learn
* Pandas

##  Model Details

* Algorithm: Linear Regression
* Input Features: Study Hours, Attendance
* Output: Predicted Marks
* Evaluation Metric: Mean Absolute Error

##  How to Run

1. Install dependencies:

```
pip install -r requirements.txt
```

2. Train model:

```
cd model
python train_model.py
```

3. Run application:

```
cd ..
python app.py
```

##  Example

Input:

```
Study Hours: 6  
Attendance: 80  
```

Output:

```
Predicted Marks: 71.89
```

---

##  Future Improvements

* Add more features (assignments, test scores)
* Use advanced models like Random Forest
* Build web interface for better UI

##  Author

Prerna
