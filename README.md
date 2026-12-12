# FLASK SQLalchemy Workout Application Backend

## Project Description

The Workout Application API is a RESTful API built using Python, Flask, Flask-SQLAlchemy, and Marshmallow. It allows users to manage workout sessions, create and manage reusable exercises, and associate exercises with specific workouts.

The application uses a SQLite database to store workout and exercise information.

### Key Features

- Create, retrieve, and delete workout sessions.
- Create and retrieve exercises.
- Delete exercises and their associated workout records.
- Add existing exercises to workouts.
- Record the number of sets, repetitions, and duration for each exercise.
- Validate incoming request data using Marshmallow schemas.
- Manage database relationships using SQLAlchemy.

### Database Models

The application uses three main database models:

**1. Workout**

Stores information about individual workout sessions.

Fields:
- `id`: Unique workout identifier.
- `date`: Date the workout took place.
- `duration_minutes`: Total workout duration in minutes.
- `notes`: Additional information about the workout.

**2. Exercise**

Stores reusable exercise definitions.

Fields:
- `id`: Unique exercise identifier.
- `name`: Name of the exercise.
- `category`: Exercise category or muscle group.
- `equipment_needed`: Equipment required to perform the exercise.

**3. WorkoutExercise**

An association model connecting workouts and exercises. It also stores exercise-specific performance information.

Fields:
- `id`: Unique association identifier.
- `workout_id`: Foreign key referencing a workout.
- `exercise_id`: Foreign key referencing an exercise.
- `reps`: Number of repetitions.
- `sets`: Number of sets.
- `duration_seconds`: Time spent performing the exercise in seconds.

---

## Installation Instructions

### 1. Clone the repository

```bash
git clone <your-repository-url>
```

Navigate into the project directory:

```bash
cd workout-application-sqlachemy
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate the virtual environment.

**Linux / macOS:**

```bash
source venv/bin/activate
```

**Windows:**

```bash
venv\Scripts\activate
```

### 3. Install dependencies

Install the required packages:

```bash
pip install -r requirements.txt
```

### 4. Configure the database

The application uses SQLite with the database URI:

```python
sqlite:///workout_application_database.db
```

### 5. Initialize database migrations

Run the following commands from the project directory:

```bash
flask --app app db init
```

This creates the migrations directory. You only need to run this command once.

Generate the initial migration:

```bash
flask --app app db migrate -m "Initial migration"
```

Apply the migration:

```bash
flask --app app db upgrade
```

**Note:** If the migrations directory already exists, do not run `db init` again. Generate and apply migrations as needed.

### 6. Seed the database

The project includes a `seed.py` file containing sample exercises, workouts, and workout-exercise associations.

Run:

```bash
python seed.py
```

The seed script adds sample records, including:
- Push-ups
- Squats
- Skipping
- Lower body workout
- Full body workout

The script also creates associations between workouts and exercises, including their sets, repetitions, and durations.

---

## Run Instructions

Start the Flask development server:

```bash
flask --app app run
```

Alternatively, run:

```bash
python app.py
```

The API will be available at:

```text
http://127.0.0.1:5000
```

You can test the endpoints using Postman, Insomnia, or curl.

---

## API Endpoints

The API provides the following endpoints:

### Workout Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/workouts` | Retrieves all workout sessions. |
| GET | `/workouts/<id>` | Retrieves a specific workout using its ID, including its associated exercises. |
| POST | `/workouts` | Creates a new workout session. |
| DELETE | `/workouts/<id>` | Deletes a workout session using its ID. |

### Exercise Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/exercises` | Retrieves all available exercises. |
| GET | `/exercises/<id>` | Retrieves a specific exercise and its associated workout records. |
| POST | `/exercises` | Creates a new exercise. |
| DELETE | `/exercises/<id>` | Deletes an exercise and its associated WorkoutExercise records. |

### WorkoutExercise Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/workouts/<workout_id>/exercises/<exercise_id>/workout_exercises` | Adds an existing exercise to a workout and records its sets, repetitions, and duration. |

---

## Example Requests

### 1. Create a Workout

**POST** `/workouts`

Request body:

```json
{
    "date": "2026-12-12",
    "duration_minutes": 45,
    "notes": "Upper body training"
}
```

### 2. Create an Exercise

**POST** `/exercises`

Request body:

```json
{
    "name": "Bench Press",
    "category": "Chest",
    "equipment_needed": "Barbell"
}
```

### 3. Add an Exercise to a Workout

**POST**

`/workouts/1/exercises/1/workout_exercises`

Request body:

```json
{
    "reps": 12,
    "sets": 3,
    "duration_seconds": 300
}
```

This associates exercise ID `1` with workout ID `1` and records its performance details.

### 4. Delete an Exercise

**DELETE** `/exercises/1`

Deletes the exercise and its associated WorkoutExercise records.

---

## Technologies Used

- Python
- Flask
- Flask-SQLAlchemy
- SQLAlchemy
- Flask-Migrate
- Marshmallow
- SQLite

## Licence
MIT

## Author

Hope Kathomi