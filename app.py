from flask import Flask, render_template, request, redirect, flash
from models.task_model import ( get_all_tasks, get_task, create_task, update_task, delete_task, mark_task_completed )
from models.user_model import get_user, create_user, get_user_by_id
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
app = Flask(__name__)
app.config["SECRET_KEY"] = "secret"

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

@login_manager.user_loader
def load_user(user_id):
    return get_user_by_id(user_id)


@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if get_user(username):
            flash("Username already exists", "error")
            return redirect('/register')
        hashed_password = generate_password_hash(password, method='pbkdf2:sha256')
        create_user(username, hashed_password)
        flash("User registered successfully!", "success")
        return redirect('/login')
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        user = get_user(username)

        if user and check_password_hash(user.password, password):
            login_user(user)
            flash("Logged in successfully!", "success")
            return redirect('/')

        flash("Invalid username or password", "error")
        return "Invalid credentials", 401
    
    return render_template('login.html')


@app.route('/')
@login_required
def index():
    tasks = get_all_tasks()
    return render_template('index.html', tasks=tasks)

@app.route('/add', methods=['GET', 'POST'])
@login_required
def add():
    if request.method == 'POST':
        task = request.form['task']
        description = request.form['description']
        create_task(task, description)
        flash("Task added successfully!", "success")
        return redirect('/')
    return render_template('add.html')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def edit(id ):
    if request.method == 'POST':
        title = request.form['task']
        description = request.form['description']
        update_task(id, title, description)
        flash("Task updated successfully!", "success")
        return redirect('/')
    task = get_task(id)
    return render_template('edit.html', task=task)

@app.route('/delete/<int:id>')
@login_required
def delete(id):
    delete_task(id)
    flash("Task deleted successfully!", "success")
    return redirect('/')

@app.route('/complete/<int:id>', methods=['POST'])
@login_required
def complete(id):
    status = request.form['is_complete']
    mark_task_completed(status, id)
    flash("Task marked as completed!", "success")
    return redirect('/')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect('/login')
if __name__ == '__main__':
    app.run(debug=True)