# # from flask import Flask, render_template, redirect, url_for, request, session, jsonify 
# # from flask_sqlalchemy import SQLAlchemy
# # from werkzeug.security import generate_password_hash, check_password_hash
# # from flask_socketio import SocketIO, emit

# # app = Flask(__name__)
# # app.secret_key = "supersecretkey"

# # # DB Config
# # app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:password@localhost/agile_workflow'
# # db = SQLAlchemy(app)

# # # SocketIO 
# # socketio = SocketIO(app, cors_allowed_origins="*")

# # # Models
# # class User(db.Model):
# #     id = db.Column(db.Integer, primary_key=True)
# #     username = db.Column(db.String(50), unique=True, nullable=False)
# #     password_hash = db.Column(db.String(255), nullable=False)
# #     role = db.Column(db.String(50), nullable=False)
# #     team_id = db.Column(db.Integer, db.ForeignKey('team.id'))

# # class Team(db.Model):
# #     id = db.Column(db.Integer, primary_key=True)
# #     name = db.Column(db.String(100), nullable=False)
# #     users = db.relationship('User', backref='team', lazy=True)
# #     tasks = db.relationship('Task', backref='team', lazy=True)

# # class Task(db.Model):
# #     id = db.Column(db.Integer, primary_key=True)
# #     title = db.Column(db.String(200), nullable=False)
# #     description = db.Column(db.Text)
# #     priority = db.Column(db.Enum('Low','Medium','High'), default='Medium')
# #     status = db.Column(db.Enum('To Do','In Progress','Done'), default='To Do')
# #     start_date = db.Column(db.Date)
# #     end_date = db.Column(db.Date)
# #     progress = db.Column(db.Integer, default=0)
# #     team_id = db.Column(db.Integer, db.ForeignKey('team.id'))

# # class Inventory(db.Model):
# #     id = db.Column(db.Integer, primary_key=True)
# #     item_name = db.Column(db.String(200), nullable=False)
# #     category = db.Column(db.Enum('Operational','Non-Operational'), nullable=False)
# #     quantity = db.Column(db.Integer, nullable=False)
# #     updated_at = db.Column(db.DateTime, server_default=db.func.now(), onupdate=db.func.now())

# # class DepartmentContact(db.Model):
# #     id = db.Column(db.Integer, primary_key=True)
# #     department_name = db.Column(db.String(100), nullable=False)
# #     contact_name = db.Column(db.String(100), nullable=False)
# #     email = db.Column(db.String(100))
# #     phone = db.Column(db.String(20))

# # # Routes
# # @app.route('/')
# # def index():
# #     return redirect(url_for('login'))

# # @app.route('/login', methods=['GET','POST'])
# # def login():
# #     if request.method == 'POST':
# #         user = User.query.filter_by(username=request.form['username']).first()
# #         if user and check_password_hash(user.password_hash, request.form['password']):
# #             session['user_id'] = user.id
# #             return redirect(url_for('taskboard'))
# #     return render_template('login.html')

# # # app.py (additions)

# # @app.route('/update_inventory', methods=['POST'])
# # def update_inventory():
# #     data = request.get_json()
# #     item_id = data.get('item_id')
# #     new_quantity = data.get('quantity')

# #     item = Inventory.query.get(item_id)
# #     if item:
# #         item.quantity = new_quantity
# #         db.session.commit()
# #         # Broadcast update to all clients
# #         socketio.emit('inventory_updated', { 
# #             'item_id': item.id,
# #             'item_name': item.item_name,
# #             'quantity': item.quantity,
# #             'category': item.category
# #         }, broadcast=True)
# #         return jsonify({"success": True})
# #     return jsonify({"success": False}), 404


# # @app.route('/taskboard')
# # def taskboard():
# #     tasks = Task.query.all()
# #     return render_template('taskboard.html', tasks=tasks)

# # @app.route('/inventory')
# # def inventory():
# #     items = Inventory.query.all()
# #     return render_template('inventory.html', items=items)

# # @app.route('/contacts')
# # def contacts():
# #     contacts = DepartmentContact.query.all()
# #     return render_template('contacts.html', contacts=contacts)


# # # API route for AJAX fallback 
# # @app.route('/update_task_status', methods=['POST']) 
# # def update_task_status(): 
# #     data = request.get_json() 
# #     task_id = data.get('task_id') 
# #     new_status = data.get('status') 
# #     task = Task.query.get(task_id) 
# #     if task: 
# #         task.status = new_status 
# #         db.session.commit() 
# #     # Broadcast update to all clients 
# #         socketio.emit('task_updated', { 
# #             'task_id': task.id, 
# #             'status': task.status 
# #             }, broadcast=True) 
# #         return jsonify({"success": True}) 
# #     return jsonify({"success": False}), 404

# # if __name__ == '__main__':
# #     app.run(debug=True)







# from flask import Flask, render_template, request, redirect, url_for, session
# from flask_mysqldb import MySQL
# from werkzeug.security import generate_password_hash, check_password_hash

# app = Flask(__name__)
# app.secret_key = "supersecretkey"

# # DB Config
# app.config['MYSQL_HOST'] = 'localhost'
# app.config['MYSQL_USER'] = 'root'
# app.config['MYSQL_PASSWORD'] = 'yourpassword'
# app.config['MYSQL_DB'] = 'agile_workflow'

# mysql = MySQL(app)

# # ---------------- LOGIN ----------------
# @app.route('/login', methods=['GET','POST'])
# def login():
#     if request.method == 'POST':
#         username = request.form['username']
#         password = request.form['password']
#         cur = mysql.connection.cursor()
#         cur.execute("SELECT * FROM users WHERE username=%s", (username,))
#         user = cur.fetchone()
#         if user and check_password_hash(user[2], password):
#             session['user'] = username
#             return redirect(url_for('tasks'))
#     return render_template('login.html')

# # ---------------- TASKS ----------------
# @app.route('/tasks')
# def tasks():
#     cur = mysql.connection.cursor()
#     cur.execute("SELECT * FROM tasks")
#     tasks = cur.fetchall()
#     return render_template('taskboard.html', tasks=tasks)

# @app.route('/tasks/add', methods=['GET','POST'])
# def add_task():
#     if request.method == 'POST':
#         data = request.form
#         cur = mysql.connection.cursor()
#         cur.execute("""INSERT INTO tasks (title, description, priority, status, start_date, end_date, progress, team_id)
#                        VALUES (%s,%s,%s,%s,%s,%s,%s,%s)""",
#                     (data['title'], data['description'], data['priority'], data['status'],
#                      data['start_date'], data['end_date'], data['progress'], data['team_id']))
#         mysql.connection.commit()
#         return redirect(url_for('tasks'))
#     return render_template('task_form.html')

# @app.route('/tasks/edit/<int:id>', methods=['GET','POST'])
# def edit_task(id):
#     cur = mysql.connection.cursor()
#     if request.method == 'POST':
#         data = request.form
#         cur.execute("""UPDATE tasks SET title=%s, description=%s, priority=%s, status=%s,
#                        start_date=%s, end_date=%s, progress=%s, team_id=%s WHERE id=%s""",
#                     (data['title'], data['description'], data['priority'], data['status'],
#                      data['start_date'], data['end_date'], data['progress'], data['team_id'], id))
#         mysql.connection.commit()
#         return redirect(url_for('tasks'))
#     cur.execute("SELECT * FROM tasks WHERE id=%s", (id,))
#     task = cur.fetchone()
#     return render_template('task_form.html', task=task)

# @app.route('/tasks/delete/<int:id>')
# def delete_task(id):
#     cur = mysql.connection.cursor()
#     cur.execute("DELETE FROM tasks WHERE id=%s", (id,))
#     mysql.connection.commit()
#     return redirect(url_for('tasks'))

# # ---------------- INVENTORY ----------------
# @app.route('/inventory')
# def inventory():
#     cur = mysql.connection.cursor()
#     cur.execute("SELECT * FROM inventory")
#     items = cur.fetchall()
#     return render_template('inventory.html', items=items)

# @app.route('/inventory/add', methods=['GET','POST'])
# def add_inventory():
#     if request.method == 'POST':
#         data = request.form
#         cur = mysql.connection.cursor()
#         cur.execute("INSERT INTO inventory (item_name, category, quantity, status) VALUES (%s,%s,%s,%s)",
#                     (data['item_name'], data['category'], data['quantity'], data['status']))
#         mysql.connection.commit()
#         return redirect(url_for('inventory'))
#     return render_template('inventory_form.html')

# @app.route('/inventory/edit/<int:id>', methods=['GET','POST'])
# def edit_inventory(id):
#     cur = mysql.connection.cursor()
#     if request.method == 'POST':
#         data = request.form
#         cur.execute("UPDATE inventory SET item_name=%s, category=%s, quantity=%s, status=%s WHERE id=%s",
#                     (data['item_name'], data['category'], data['quantity'], data['status'], id))
#         mysql.connection.commit()
#         return redirect(url_for('inventory'))
#     cur.execute("SELECT * FROM inventory WHERE id=%s", (id,))
#     item = cur.fetchone()
#     return render_template('inventory_form.html', item=item)

# @app.route('/inventory/delete/<int:id>')
# def delete_inventory(id):
#     cur = mysql.connection.cursor()
#     cur.execute("DELETE FROM inventory WHERE id=%s", (id,))
#     mysql.connection.commit()
#     return redirect(url_for('inventory'))

# # ---------------- CONTACTS ----------------
# @app.route('/contacts')
# def contacts():
#     cur = mysql.connection.cursor()
#     cur.execute("SELECT * FROM departments")
#     contacts = cur.fetchall()
#     return render_template('contacts.html', contacts=contacts)

# @app.route('/contacts/add', methods=['GET','POST'])
# def add_contact():
#     if request.method == 'POST':
#         data = request.form
#         cur = mysql.connection.cursor()
#         cur.execute("INSERT INTO departments (name, contact_person, contact_email, contact_phone) VALUES (%s,%s,%s,%s)",
#                     (data['name'], data['contact_person'], data['contact_email'], data['contact_phone']))
#         mysql.connection.commit()
#         return redirect(url_for('contacts'))
#     return render_template('contact_form.html')

# @app.route('/contacts/edit/<int:id>', methods=['GET','POST'])
# def edit_contact(id):
#     cur = mysql.connection.cursor()
#     if request.method == 'POST':
#         data = request.form
#         cur.execute("UPDATE departments SET name=%s, contact_person=%s, contact_email=%s, contact_phone=%s WHERE id=%s",
#                     (data['name'], data['contact_person'], data['contact_email'], data['contact_phone'], id))
#         mysql.connection.commit()
#         return redirect(url_for('contacts'))
#     cur.execute("SELECT * FROM departments WHERE id=%s", (id,))
#     contact = cur.fetchone()
#     return render_template('contact_form.html', contact=contact)

# @app.route('/contacts/delete/<int:id>')
# def delete_contact(id):
#     cur = mysql.connection.cursor()
#     cur.execute("DELETE FROM departments WHERE id=%s", (id,))
#     mysql.connection.commit()
#     return redirect(url_for('contacts'))

# if __name__ == "__main__":
#     app.run(debug=True)






from settings import Config
from flask import Flask, render_template, redirect, url_for, request, flash
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager, login_user, logout_user, login_required, current_user

# Initialize app
app = Flask(__name__)
app.config.from_object(Config)


# Database
db = SQLAlchemy(app)
# migrate = Migrate(app, db)

# # Login manager
# login_manager = LoginManager(app)
# login_manager.login_view = "login"


@app.route("/") 
def index(): 
    return "Flask is running!"

## Import models
# from models.user import User
# from models.task import Task
# from models.inventory import Inventory
# from models.department import Department
# from models.team import Team

# @login_manager.user_loader
# def load_user(user_id):
#     return User.query.get(int(user_id))

# # ------------------ ROUTES ------------------

# @app.route("/")
# @login_required
# def dashboard():
#     return render_template("dashboard.html",
#                            task_count=Task.query.count(),
#                            inventory_count=Inventory.query.count(),
#                            department_count=Department.query.count())

# # ---------- AUTH ----------
# @app.route("/login", methods=["GET", "POST"])
# def login():
#     if request.method == "POST":
#         user = User.query.filter_by(username=request.form["username"]).first()
#         if user and user.check_password(request.form["password"]):
#             login_user(user)
#             return redirect(url_for("dashboard"))
#         flash("Invalid credentials")
#     return render_template("login.html")

# @app.route("/logout")
# @login_required
# def logout():
#     logout_user()
#     return redirect(url_for("login"))

# # ---------- TASKBOARD ----------
# @app.route("/taskboard")
# @login_required
# def taskboard():
#     tasks = Task.query.all()
#     return render_template("taskboard.html", tasks=tasks)

# @app.route("/task/add", methods=["POST"])
# @login_required
# def add_task():
#     task = Task(title=request.form["title"],
#                 description=request.form["description"],
#                 priority=request.form["priority"],
#                 deadline=request.form["deadline"],
#                 progress="To Do",
#                 team_id=current_user.team_id)
#     db.session.add(task)
#     db.session.commit()
#     return redirect(url_for("taskboard"))

# @app.route("/task/edit/<int:task_id>", methods=["POST"])
# @login_required
# def edit_task(task_id):
#     task = Task.query.get_or_404(task_id)
#     task.title = request.form["title"]
#     task.description = request.form["description"]
#     task.priority = request.form["priority"]
#     db.session.commit()
#     return redirect(url_for("taskboard"))

# @app.route("/task/delete/<int:task_id>", methods=["POST"])
# @login_required
# def delete_task(task_id):
#     task = Task.query.get_or_404(task_id)
#     db.session.delete(task)
#     db.session.commit()
#     return redirect(url_for("taskboard"))

# # ---------- INVENTORY ----------
# @app.route("/inventory")
# @login_required
# def inventory():
#     items = Inventory.query.all()
#     return render_template("inventory.html", inventory=items)

# @app.route("/inventory/add", methods=["POST"])
# @login_required
# def add_inventory():
#     item = Inventory(name=request.form["name"],
#                      type=request.form["type"],
#                      status=request.form["status"],
#                      quantity=request.form["quantity"],
#                      department_id=1)  # demo: assign to dept 1
#     db.session.add(item)
#     db.session.commit()
#     return redirect(url_for("inventory"))

# @app.route("/inventory/edit/<int:item_id>", methods=["POST"])
# @login_required
# def edit_inventory(item_id):
#     item = Inventory.query.get_or_404(item_id)
#     item.name = request.form["name"]
#     item.quantity = request.form["quantity"]
#     item.status = request.form["status"]
#     db.session.commit()
#     return redirect(url_for("inventory"))

# @app.route("/inventory/delete/<int:item_id>", methods=["POST"])
# @login_required
# def delete_inventory(item_id):
#     item = Inventory.query.get_or_404(item_id)
#     db.session.delete(item)
#     db.session.commit()
#     return redirect(url_for("inventory"))

# # ---------- CONTACTS ----------
# @app.route("/contacts")
# @login_required
# def contacts():
#     departments = Department.query.all()
#     return render_template("contacts.html", departments=departments)

# @app.route("/contacts/add", methods=["POST"])
# @login_required
# def add_contact():
#     dept = Department(name=request.form["name"],
#                       contact_name=request.form["contact_name"],
#                       contact_email=request.form["contact_email"],
#                       contact_phone=request.form["contact_phone"])
#     db.session.add(dept)
#     db.session.commit()
#     return redirect(url_for("contacts"))

# @app.route("/contacts/edit/<int:dept_id>", methods=["POST"])
# @login_required
# def edit_contact(dept_id):
#     dept = Department.query.get_or_404(dept_id)
#     dept.contact_name = request.form["contact_name"]
#     dept.contact_email = request.form["contact_email"]
#     dept.contact_phone = request.form["contact_phone"]
#     db.session.commit()
#     return redirect(url_for("contacts"))

# @app.route("/contacts/delete/<int:dept_id>", methods=["POST"])
# @login_required
# def delete_contact(dept_id):
#     dept = Department.query.get_or_404(dept_id)
#     db.session.delete(dept)
#     db.session.commit()
#     return redirect(url_for("contacts"))

# # ------------------ MAIN ------------------
# if __name__ == "__main__":
#     app.run(debug=True)
