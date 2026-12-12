from flask import Flask, jsonify, request
from flask_migrate import Migrate
from db_connection import db
from schemas.workout_schema import WorkoutSchema
from models.workout import Workout
from models.exercise import Exercise
from models.workoutexercises import WorkoutExercise
from marshmallow import ValidationError
from datetime import datetime

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///workout_application_database.db"

db.init_app(app)
migrate = Migrate(app, db)
work_out_schema = WorkoutSchema()

@app.route("/workouts", methods=["GET"])
def GetWorkout():
    data = Workout.query.all()
    workout_data = work_out_schema.dump(data, many=True)
    return jsonify({"created workouts: " : workout_data})

@app.route("/workouts/<int:id>")
def GetSpecificWorkout(id):
    data = db.session.get(Workout, id)

    if data is None:
        return jsonify({"error": "Workout cannot be found"}), 404
    
    workout_data = work_out_schema.dump(data)
    return jsonify({"Workout found: " : workout_data})


@app.route("/workouts", methods=["POST"])
def CreateWorkout():
    data = request.get_json()
    date_string = data.get("date")
    data["date"] = datetime.strptime(date_string,"%Y-%m-%d").date()
    # print(data["date"])
 
    try:
        data = work_out_schema.load(data)
        workout = Workout(**data)
        db.session.add(workout)
        db.session.commit()
        return jsonify({"message":"workout created successfully"}),201
    except ValidationError as error:
        return jsonify({"Validation error on workout schema:", error.messages}),400

@app.route("/workouts/<int:id>", methods=["DELETE"])
def DeleteWorkout(id):
    data = db.session.get(Workout, id)
    if data is None:
        return jsonify({"error": "Workout cannot be found"}), 404
    db.session.delete(data)
    db.session.commit()
    return jsonify({"message" : f"Workout id-{id} deleted"}),200
    

if __name__ == '__main__':
    app.run(debug=True)