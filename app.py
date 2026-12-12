from flask import Flask, jsonify, request
from flask_migrate import Migrate
from db_connection import db

from schemas import WorkoutSchema
from schemas import ExerciseSchema
from schemas import WorkoutExerciseSchema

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
exercise_schema = ExerciseSchema()

#workout routes
@app.route("/workouts", methods=["GET"])
def GetWorkout():
    data = Workout.query.all()
    workout_data = work_out_schema.dump(data, many=True)
    return jsonify({"created workouts: " : workout_data})

@app.route("/workouts/<int:id>", methods=["GET"])
def GetSpecificWorkout(id):
    workout = db.session.get(Workout, id)

    if workout is None:
        return jsonify({"error": "Workout cannot be found"}), 404
    
    workout_data = work_out_schema.dump(workout)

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

@app.route("/workouts/<int:workout_id>/exercises/<int:exercise_id>/workout_exercises", methods=["POST"])
def AddExerciseToWorkout(workout_id, exercise_id):

    workout = db.session.get(Workout, workout_id)
    if workout is None:
        return jsonify({"error": "Workout not found"}), 404

    exercise = db.session.get(Exercise, exercise_id)

    if exercise is None:
        return jsonify({"error": "Exercise not found"}), 404
    
    data = request.get_json()

    try:
        # Instantiate schema and validate user data
        workout_exercise_schema = WorkoutExerciseSchema()
        workout_exercise_data = workout_exercise_schema.load(data)

        workout_exercise = WorkoutExercise(
            workout=workout,
            exercise=exercise,
            reps=workout_exercise_data["reps"],
            sets=workout_exercise_data["sets"],
            duration_seconds=workout_exercise_data.get("duration_seconds")
        )

        db.session.add(workout_exercise)
        db.session.commit()

        return jsonify({
            "message": "Exercise added to workout successfully",
            "data": {
                "workout_id": workout.id,
                "exercise_id": exercise.id,
                "exercise_name": exercise.name,
                "reps": workout_exercise.reps,
                "sets": workout_exercise.sets,
                "duration_seconds": workout_exercise.duration_seconds
            }
        }), 201

    except ValidationError as error:
        return jsonify({"error": error.messages}), 400


@app.route("/exercises", methods=["GET"])
def get_exercises():

    exercises = Exercise.query.all()
    exercises_data = exercise_schema.dump(exercises, many=True)

    return jsonify({
        "exercises": exercises_data
    }), 200


@app.route("/exercises/<int:id>", methods=["GET"])
def get_specific_exercise(id):
    exercise = db.session.get(Exercise, id)
    if exercise is None:
        return jsonify({"error": "Exercise not found"}), 404

    exercise_data = exercise_schema.dump(exercise)
    return jsonify({"exercise": exercise_data}), 200


@app.route("/exercises", methods=["POST"])
def create_exercise():
    data = request.get_json(silent=True)

    if not data:
        return jsonify({"error": "Request body must contain JSON data"}), 400

    try:
        validated_data = exercise_schema.load(data)
        exercise = Exercise(**validated_data)
        db.session.add(exercise)
        db.session.commit()
        return jsonify({
            "message": "Exercise created successfully",
            "exercise": exercise_schema.dump(exercise)
        }), 201

    except ValidationError as error:
        return jsonify({"error": error.messages}), 400


@app.route("/exercises/<int:id>", methods=["DELETE"])
def delete_exercise(id):
    exercise = db.session.get(Exercise, id)

    if exercise is None:
        return jsonify({"error": "Exercise not found"}), 404

    associated_records = WorkoutExercise.query.filter_by(
        exercise_id=id
    ).all()

    for record in associated_records:
        db.session.delete(record)

    db.session.delete(exercise)
    db.session.commit()

    return jsonify({
        "message": "Exercise and associated workout records deleted successfully",
        "exercise_id": id,
        "deleted_associations": len(associated_records)
    }), 200

if __name__ == '__main__':
    app.run(debug=True)
