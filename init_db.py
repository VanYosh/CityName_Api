from flask_sqlalchemy import SQLAlchemy
from flask import Flask

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///cities.db'
db = SQLAlchemy(app)

class City(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)

# Create DB + table
with app.app_context():
    db.create_all()

    # Insert sample data
    sample_cities = ["Adelaide", "Austin", "Athens", "Boston", "Brisbane", "Berlin", "Canberra", "Chicago", "Copenhagen"]
    for city in sample_cities:
        db.session.add(City(name=city))
    db.session.commit()
