from marshmallow import Schema, fields, validate


# Basic workout information (no nested exercises)
class WorkoutSummarySchema(Schema):
    id = fields.Integer()
    date = fields.Date()
    duration_minutes = fields.Integer()
    notes = fields.String()


# WorkoutExercise schema
class WorkoutExerciseSchema(Schema):
    id = fields.Integer(dump_only=True)

    workout_id = fields.Integer(load_only=True)
    exercise_id = fields.Integer(load_only=True)

    reps = fields.Integer(
        required=True,
        validate=validate.Range(min=1)
    )

    sets = fields.Integer(
        required=True,
        validate=validate.Range(min=1)
    )

    duration_seconds = fields.Integer(
        allow_none=True,
        load_default=None,
        validate=validate.Range(min=30)
    )

    exercise = fields.Nested(
        lambda: ExerciseSchema(),
        dump_only=True
    )

    workout = fields.Nested(
        WorkoutSummarySchema,
        dump_only=True
    )


# Workout schema
class WorkoutSchema(Schema):
    id = fields.Integer(dump_only=True)

    date = fields.Date()

    duration_minutes = fields.Integer(
        validate=validate.Range(min=1)
    )

    notes = fields.String(
        validate=validate.Length(min=3)
    )

    exercises = fields.Nested(
        WorkoutExerciseSchema,
        many=True,
        dump_only=True
    )


# Exercise schema
class ExerciseSchema(Schema):
    id = fields.Integer(dump_only=True)

    name = fields.String(
        required=True,
        validate=validate.Length(min=3)
    )

    category = fields.String(
        validate=validate.Length(min=3)
    )

    equipment_needed = fields.String(
        validate=validate.Length(min=3)
    )

    workouts = fields.Nested(
        WorkoutExerciseSchema,
        many=True,
        dump_only=True
    )
