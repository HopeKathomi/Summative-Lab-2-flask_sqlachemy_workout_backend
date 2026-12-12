from db_connection import db
# from models.workoutexercises import WorkoutExercises

class Workout(db.Model):
    __tablename__ = "workouts"

    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.Date, nullable=False)
    duration_minutes = db.Column(db.Integer, nullable=False)
    notes = db.Column(db.String(200))
    exercises = db.relationship("WorkoutExercise", back_populates = "workout", cascade = "all, delete-orphan")
   
    