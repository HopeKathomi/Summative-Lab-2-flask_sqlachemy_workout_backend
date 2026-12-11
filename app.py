from flask import Flask, jsonify
from flask_migrate import Migrate
from db_connection import db
from schemas.workout_schema import WorkoutSchema
from models.workout import Workout
from models.exercise import Exercise
from models.workoutexercises import WorkoutExercise
from marshmallow import ValidationError

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///workout_application_database.db"

db.init_app(app)
migrate = Migrate(app, db)
work_out_schema = WorkoutSchema()

@app.route("/")
def home():
    data = {
    "notes" : "well done"
    }
    try:
        data = work_out_schema.load(data)
        print(data)
    except ValidationError as error:
        print("Validation error on workout schema:", error.messages)
    return jsonify({"data":data})
    

if __name__ == '__main__':
    app.run(debug=True)