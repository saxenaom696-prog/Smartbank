from flask import Flask, render_template, request, redirect, flash
import mysql.connector

app = Flask(__name__)
app.secret_key = "smartbank123"

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",      # change if needed
    database="smartbank"
)
cursor = db.cursor(dictionary=True)

@app.route('/')
def home():
    cursor.execute("SELECT a.acc_no, c.name, a.acc_type, a.balance "
                   "FROM accounts a JOIN customers c ON a.cust_id=c.cust_id")
    accounts = cursor.fetchall()
    return render_template('index.html', accounts=accounts)

@app.route('/transfer', methods=['POST'])
def transfer():
    from_acc = request.form['from_acc']
    to_acc = request.form['to_acc']
    amount = float(request.form['amount'])
    try:
        cursor.callproc('transfer_money', (from_acc, to_acc, amount))
        db.commit()
        flash("✅ Transfer Successful!", "success")
    except Exception as e:
        db.rollback()
        flash(f"❌ {str(e)}", "danger")
    return redirect('/')

@app.route('/transactions')
def transactions():
    cursor.execute("""
        SELECT c.name, t.txn_type, t.amount, t.txn_date
        FROM customers c
        JOIN accounts a ON c.cust_id=a.cust_id
        JOIN transactions t ON a.acc_no=t.acc_no
        ORDER BY t.txn_date DESC
    """)
    data = cursor.fetchall()
    return render_template('transactions.html', data=data)

if __name__ == "__main__":
    app.run(debug=True)
