from flask import Flask, render_template, request, redirect, url_for, flash
import os

app = Flask(__name__)
app.secret_key = "farm_secret_key"

# ----------------------------
# Home Page
# ----------------------------
@app.route('/')
def index():
    return render_template('index.html')


# ----------------------------
# Login Page
# ----------------------------
@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        email = request.form.get("email")
        password = request.form.get("password")

        # Demo Login
        if email == "farmer@gmail.com" and password == "1234":
            flash("Login Successful!", "success")
            return redirect(url_for('index'))
        else:
            flash("Invalid Email or Password", "danger")

    return render_template("login.html")


# ----------------------------
# Crop Recommendation
# ----------------------------
@app.route("/crop", methods=["GET", "POST"])
def crop():

    details = None

    if request.method == "POST":

        location = request.form["location"]
        soil = request.form["soil"]
        season = request.form["season"]

        crop_data = {

            ("Black Soil", "Kharif"): {
                "crop": "Cotton",
                "water": "Moderate",
                "temperature": "21-30°C",
                "ph": "6.0 - 8.0",
                "duration": "150-180 days",
                "fertilizer": "NPK (80:40:40 kg/ha)",
                "yield": "2-3 tonnes/hectare",
                "disease": "Bollworm, Leaf Spot",
                "prevention": "Use certified seeds and spray recommended pesticides.",
                "sowing": "June - July",
                "harvest": "November - January"
            },

            ("Black Soil", "Rabi"): {
                "crop": "Wheat",
                "water": "Moderate",
                "temperature": "15-25°C",
                "ph": "6.0 - 7.5",
                "duration": "110-140 days",
                "fertilizer": "NPK (120:60:40 kg/ha)",
                "yield": "3-5 tonnes/hectare",
                "disease": "Rust, Powdery Mildew",
                "prevention": "Use resistant varieties and fungicides.",
                "sowing": "October - November",
                "harvest": "March - April"
            },

            ("Red Soil", "Kharif"): {
                "crop": "Groundnut",
                "water": "Low to Moderate",
                "temperature": "25-30°C",
                "ph": "6.0 - 7.0",
                "duration": "100-120 days",
                "fertilizer": "NPK (20:40:40 kg/ha)",
                "yield": "2-4 tonnes/hectare",
                "disease": "Leaf Spot",
                "prevention": "Crop rotation and fungicide spray.",
                "sowing": "June - July",
                "harvest": "October - November"
            },

            ("Alluvial Soil", "Kharif"): {
                "crop": "Rice",
                "water": "High",
                "temperature": "20-35°C",
                "ph": "5.5 - 7.0",
                "duration": "120-150 days",
                "fertilizer": "NPK (120:60:40 kg/ha)",
                "yield": "4-6 tonnes/hectare",
                "disease": "Blast Disease",
                "prevention": "Maintain field hygiene and use disease-resistant varieties.",
                "sowing": "June - July",
                "harvest": "October - November"
            },

            ("Clay Soil", "Rabi"): {
                "crop": "Barley",
                "water": "Moderate",
                "temperature": "12-25°C",
                "ph": "6.0 - 7.5",
                "duration": "90-120 days",
                "fertilizer": "NPK (60:30:20 kg/ha)",
                "yield": "3-4 tonnes/hectare",
                "disease": "Loose Smut",
                "prevention": "Treat seeds before sowing.",
                "sowing": "October",
                "harvest": "March"
            },

            ("Loamy Soil", "Summer"): {
                "crop": "Tomato",
                "water": "Moderate",
                "temperature": "20-30°C",
                "ph": "6.0 - 7.0",
                "duration": "90-120 days",
                "fertilizer": "NPK (100:50:50 kg/ha)",
                "yield": "40-60 tonnes/hectare",
                "disease": "Early Blight",
                "prevention": "Apply fungicides and avoid overwatering.",
                "sowing": "January - February",
                "harvest": "April - June"
            }

        }

        details = crop_data.get((soil, season))

        if details:
            details["location"] = location

    return render_template("crop.html", details=details)


# ----------------------------
# Weather Prediction
# ----------------------------
@app.route('/weather', methods=['GET', 'POST'])
def weather():

    weather_data = None

    if request.method == "POST":

        city = request.form["city"]

        # Replace this with Weather API
        weather_data = {
            "city": city,
            "temperature": "30°C",
            "humidity": "70%",
            "condition": "Sunny ☀️"
        }

    return render_template(
        "weather.html",
        weather=weather_data
    )


# ----------------------------
# Disease Detection
# ----------------------------
UPLOAD_FOLDER = "static/uploads"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


@app.route('/disease', methods=['GET', 'POST'])
def disease():

    prediction = None
    image = None

    if request.method == "POST":

        file = request.files["image"]

        if file:

            filename = file.filename

            filepath = os.path.join(
                app.config["UPLOAD_FOLDER"],
                filename
            )

            file.save(filepath)

            image = filepath

            # Replace with your AI Disease Model
            prediction = "Healthy Plant 🌿"

    return render_template(
        "disease.html",
        prediction=prediction,
        image=image
    )


# ----------------------------
# Contact Page
# ----------------------------
@app.route('/contact')
def contact():

    return render_template("contact.html")


# ----------------------------
# Logout
# ----------------------------
@app.route('/logout')
def logout():

    flash("Logged Out Successfully", "info")

    return redirect(url_for("index"))


# ----------------------------
# Error Page
# ----------------------------
@app.errorhandler(404)
def page_not_found(error):

    return "<h2>404 Page Not Found</h2>", 404


# ----------------------------
# Run App
# ----------------------------
if __name__ == "__main__":

    app.run(
        debug=True,
        host="0.0.0.0",
        port=5000
    )