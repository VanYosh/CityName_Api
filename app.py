from flask import Flask, render_template, request
from flask_sqlalchemy import SQLAlchemy
import random

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///cities.db'
db = SQLAlchemy(app)

class City(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)

@app.route('/city/<letter>', methods=['GET'])
def get_city(letter):
    letter = letter.lower()
    # Query cities that start with the given letter (case-insensitive)
    cities = City.query.filter(City.name.ilike(f'{letter}%')).all()

    if cities:
        chosen = random.choice(cities)
        return {"city": chosen.name}
    else:
        return {"error": "No cities found for that letter"}, 404

@app.route('/')
def index():
	return render_template('index.html')

app.run(host="0.0.0.0", port=5000)
