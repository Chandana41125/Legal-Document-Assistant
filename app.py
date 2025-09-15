from flask import Flask, render_template, request
from flask_sqlalchemy import SQLAlchemy
from config import Config

# Initialize Flask app
app = Flask(__name__)
app.config.from_object(Config)

# Initialize DB
db = SQLAlchemy(app)

# ------------------ Day-1 ------------------
@app.route("/")
def home():
    return "✅ Legal Document Assistant is running!"


# ------------------ Day-2 ------------------
# Create a User model (table)
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)

    def __repr__(self):
        return f"<User {self.name}>"

# Create tables
with app.app_context():
    db.create_all()

# Route to add a user
@app.route('/add_user/<username>')
def add_user(username):
    new_user = User(name=username)
    db.session.add(new_user)
    db.session.commit()
    return f"👤 User '{username}' added successfully!"

# Route to list all users
@app.route('/users')
def list_users():
    users = User.query.all()
    return "<br>".join([f"{u.id} - {u.name}" for u in users])


# ------------------ Run App ------------------
if __name__ == "__main__":
    app.run(debug=True)
