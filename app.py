from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="lavanya1234",
    database="leave_management"
)

cursor = db.cursor(dictionary=True)


@app.route('/')
def index():
    return render_template('index.html')


# Employee dashboard
@app.route('/employee')
def employee():
    return render_template('employee.html')


# Submit leave request
@app.route('/submit', methods=['POST'])
def submit():

    employee_id = request.form['employee_id']
    leave_type = request.form['leave_type']
    start_date = request.form['start_date']
    end_date = request.form['end_date']
    reason = request.form['reason']

    cursor.execute("""
        INSERT INTO Leave_Requests
        (employee_id, leave_type, start_date,
        end_date, reason)
        VALUES (%s,%s,%s,%s,%s)
    """, (employee_id, leave_type,
          start_date, end_date, reason))

    db.commit()

    return redirect('/history')


# View leave history
@app.route('/history')
def history():

    cursor.execute("""
        SELECT * FROM Leave_Requests
    """)

    requests = cursor.fetchall()

    return render_template(
        'history.html',
        requests=requests
    )


# Admin dashboard
@app.route('/admin')
def admin():

    cursor.execute("""
        SELECT Leave_Requests.*, Employees.employee_name
        FROM Leave_Requests
        JOIN Employees
        ON Leave_Requests.employee_id =
        Employees.employee_id
        ORDER BY leave_id DESC
    """)

    requests = cursor.fetchall()

    return render_template(
        'admin.html',
        requests=requests
    )


# Approve or reject leave
@app.route('/update/<int:leave_id>/<status>')
def update(leave_id, status):

    if status in ['Approved', 'Rejected']:

        cursor.execute("""
            UPDATE Leave_Requests
            SET status=%s
            WHERE leave_id=%s
        """, (status, leave_id))

        db.commit()

    return redirect('/admin')


if __name__ == '__main__':
    app.run(debug=True)