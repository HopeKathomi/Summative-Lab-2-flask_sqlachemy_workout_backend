from datetime import date
from app import app
from db_connection import db
from models.workout import Workout
from models.exercise import Exercise
from models.workoutexercises import WorkoutExercise


with app.app_context():


    pushups = Exercise(
        name="Push-ups",
        category="Chest",
        equipment_needed="None"
    )

    squats = Exercise(
        name="Squats",
        category="Legs",
        equipment_needed="None"
    )

    skipping = Exercise(
        name="skipping",
        category="arms and legs",
        equipment_needed="rope"
    )

    db.session.add_all([
        pushups,
        squats,
        skipping
    ])

    db.session.flush()


    legs = Workout(
        date=date(2026, 12, 10),
        duration_minutes=45,
        notes="Lower body training"
    )

    full_body = Workout(
        date=date(2026, 12, 11),
        duration_minutes=60,
        notes="Full body training"
    )

    db.session.add_all([
        legs,
        full_body
    ])

    db.session.flush()


    workout_exercises = [

        WorkoutExercise(
            workout=legs,
            exercise=pushups,
            sets=3,
            reps=13,
            duration_seconds = 300
        ),

        WorkoutExercise(
            workout=legs,
            exercise=skipping,
            sets=4,
            reps=16,
            duration_seconds = 420
        ),

        WorkoutExercise(
            workout=full_body,
            exercise=pushups,
            sets=6,
            reps=15,
            duration_seconds = 480
        ),

        WorkoutExercise(
            workout=full_body,
            exercise=squats,
            sets=4,
            reps=10,
            duration_seconds = 540
        )
    ]

    db.session.add_all(workout_exercises)

    db.session.commit()

    print("Initial data added to database")
