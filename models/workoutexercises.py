from db_connection import db
# from models.workout import Workout
# from models.exercise import Exercise

class WorkoutExercise(db.Model):
    __tablename__ = "workout_exercises"
    id = db.Column(db.Integer, primary_key=True)
    workout_id = db.Column(db.Integer, db.ForeignKey("workouts.id"), nullable=False)
    exercise_id =db.Column(db.Integer, db.ForeignKey("exercises.id"), nullable=False)
    reps = db.Column(db.Integer, nullable=False)
    sets = db.Column(db.Integer, nullable=False)
    duration_seconds = db.Column(db.Integer, nullable=False)

    workout = db.relationship(
    "Workout",
    back_populates="exercises"
    )

    exercise = db.relationship(
        "Exercise",
        back_populates="workout_exercises"
    )