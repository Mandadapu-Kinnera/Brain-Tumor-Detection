from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = 'your_secret_key'  

@app.route('/')
def login():
    return render_template('login.html')

@app.route('/welcome', methods=['POST'])
def welcome():
    username = request.form.get('username')
    password = request.form.get('password')

    
    if username == 'admin' and password == 'password':
        return render_template('welcome.html')
    else:
        flash('Invalid credentials. Please try again.', 'error')
        return redirect(url_for('login'))

@app.route('/home')
def home():
    return render_template('home.html')

if __name__ == '__main__':
    app.run(debug=True)
