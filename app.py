from flask import Flask, render_template, request
import smtplib

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/send', methods=['POST'])
def send():
    name = request.form['name']
    email = request.form['email']
    message = f" SOS Alert from {name}\nPlease check on them immediately."

    # Send email
    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login("attadakarthik014@gmail.com", "jtpz lmck igdi meyb")
        server.sendmail("attadakarthik014@gmail.com", email, message)
        server.quit()
        return render_template("success.html")
    except Exception as e:
        return f"Failed to send email. Error: {str(e)}"


if __name__ == '__main__':
    app.run(debug=True)

