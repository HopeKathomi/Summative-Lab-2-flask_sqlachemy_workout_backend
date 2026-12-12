from marshmallow import Schema, fields, validate
from .workout_exercise_schema import WorkoutExerciseSchema

class WorkoutSchema(Schema):
    id = fields.Integer(dump_only=True)
    date =fields.Date()
    duration_minutes =fields.Integer(validate = validate.Range(min=1))
    notes = fields.String(validate = validate.Length(min=3))
    exercises = fields.Nested(WorkoutExerciseSchema,many=True)
