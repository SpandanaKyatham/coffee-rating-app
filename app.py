from flask import Flask, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///coffee.db'

db = SQLAlchemy(app)

# Database Table
class Coffee(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100))

    votes = db.Column(db.Integer, default=0)

# Home Page
@app.route('/')
def home():

    coffees = Coffee.query.all()

    html = "<h1>Coffee Rating App</h1>"

    for coffee in coffees:

        html += f"""

        <h3>{coffee.name}</h3>

        <p>Votes: {coffee.votes}</p>

        <a href='/vote/{coffee.id}'>
            <button>Vote</button>
        </a>

        <hr>

        """

    return html

# Vote Function
@app.route('/vote/<int:id>')
def vote(id):

    coffee = Coffee.query.get(id)

    coffee.votes += 1

    db.session.commit()

    return redirect('/')

# Create Database
with app.app_context():

    db.create_all()

    # Add coffee items first time only
    if Coffee.query.count() == 0:

        db.session.add(Coffee(name="Cold Coffee"))

        db.session.add(Coffee(name="Latte"))

        db.session.add(Coffee(name="Cappuccino"))

        db.session.commit()

app.run(debug=True)