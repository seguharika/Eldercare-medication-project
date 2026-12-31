from flask import Flask, render_template
import pyttsx3

app = Flask(__name__)

# -------------------------------
# Voice alert function
# -------------------------------
def voice_alert(message):
    engine = pyttsx3.init()
    engine.say(message)
    engine.runAndWait()

# -------------------------------
# Home / Login page
# -------------------------------
@app.route('/')
def home():
    return render_template('login.html')

# -------------------------------
# Elder dashboard
# -------------------------------
@app.route('/elder')
def elder():
    # Example medicines for demo
    medicines = ["Medicine A", "Medicine B"]

    # Voice alerts for each medicine
    for med in medicines:
        voice_alert(f"Reminder! Please take your {med} now.")

    # Render Elder page and send medicines list
    return render_template('elder.html', medicines=medicines)

# -------------------------------
# Caregiver dashboard
# -------------------------------
@app.route('/caregiver')
def caregiver():
    # Example elder status list
    elders_status = [
        {"name": "Elder 1", "medicine": "Medicine A", "status": "Taken"},
        {"name": "Elder 2", "medicine": "Medicine B", "status": "Not Taken"}
    ]
    return render_template('caregiver.html', elders_status=elders_status)

# -------------------------------
# Alerts page
# -------------------------------
@app.route('/alert')
def alert():
    # Example alert messages
    alerts = [
        "Elder 2 missed Medicine B",
        "Elder 3 missed Medicine C"
    ]
    return render_template('alert.html', alerts=alerts)

# -------------------------------
# Run the app
# -------------------------------
if __name__ == '__main__':
    app.run(debug=False)
