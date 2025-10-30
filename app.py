from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def start():
    return render_template('start.html')

@app.route('/index')
def index():
    return render_template('index.html')

@app.route('/tracker', methods=['POST'])
def tracker():
    name = request.form['name']
    age = int(request.form['age'])
    height = float(request.form['height'])
    weight = float(request.form['weight'])

    # BMI Calculation
    bmi = round(weight / ((height / 100) ** 2), 2)

    # Determine BMI category
    if bmi < 18.5:
        category = "Underweight"
    elif 18.5 <= bmi < 24.9:
        category = "Normal weight"
    elif 25 <= bmi < 29.9:
        category = "Overweight"
    else:
        category = "Obese"

    # Sleep recommendation based on age
    if age < 18:
        sleep = 9
    elif 18 <= age <= 60:
        sleep = 8
    else:
        sleep = 7

    # Water intake based on weight (approx. 35ml per kg)
    water = round(weight * 0.035, 2)

    return render_template(
        'tracker.html',
        name=name.capitalize(),
        bmi=bmi,
        category=category,
        sleep=sleep,
        water=water
    )

if __name__ == "__main__":
    app.run(debug=True)

