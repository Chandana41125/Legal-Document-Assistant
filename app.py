from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import text  

app = Flask(__name__)

# Configure DB connection
app.config['SQLALCHEMY_DATABASE_URI'] = "mysql+pymysql://root:NSCh%40ndu63611@localhost/LEGAL_ASSISTANT"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize DB
db = SQLAlchemy(app)

# Test DB connection
try:
    with app.app_context():
         db.session.execute(text('SELECT 1')) 
    print("✅ Database connected successfully!")
except Exception as e:
    print("❌ Database connection failed:", e)

# Home Route
@app.route('/')
def home():
    return "✅ Legal Document Assistant is running!"

if __name__ == "__main__":
    app.run(debug=True)
