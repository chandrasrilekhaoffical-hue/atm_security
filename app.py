from flask import Flask, render_template, request, redirect, session

app = Flask(__name__)
app.secret_key = 'atm_secret_key'

# Predefined users (Card Number:PIN:Balance)
users = {
    '123456': {'pin': '1234', 'balance': 10000},
    '654321': {'pin': '4321', 'balance': 5000}
}

@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        card = request.form['card']
        pin = request.form['pin']
        user = users.get(card)
        if user and user['pin'] == pin:
            session['card'] = card
            session['balance'] = user['balance']
            return redirect('/dashboard')
        else:
            return "Invalid Card Number or PIN"
    return render_template('login.html')

@app.route('/dashboard')
def dashboard():
    if 'card' not in session:
        return redirect('/')
    return render_template('dashboard.html', balance=session['balance'])

@app.route('/withdraw', methods=['POST'])
def withdraw():
    if 'card' not in session:
        return redirect('/')
    amount = int(request.form['amount'])
    if amount <= session['balance']:
        session['balance'] -= amount
        users[session['card']]['balance'] = session['balance']
        return redirect('/dashboard')
    else:
        return "Insufficient Balance"

@app.route('/logout')
def logout():
    session.clear()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
