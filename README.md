# Travel Plan Manager

A simple Django-based web application that helps users create, view, update, and delete their travel plans. It provides an organized way to manage travel details, including destinations, dates, budgets, and the number of travelers.

## Features

- Create new travel plans.
- View all available travel plans.
- View individual travel plan details.
- Update existing travel plans.
- Delete travel plans with confirmation.
- User-friendly interface with custom CSS styling.
- Form handling using Django ModelForms.

## Technologies Used

- **Backend:** Python, Django
- **Frontend:** HTML, CSS
- **Database:** SQLite
- **Version Control:** Git and GitHub

## Project Structure

```text
Travel_Plan/
│
├── travel_plan/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── travel_app/
│   ├── migrations/
│   ├── static/
│   │   └── travel_app/
│   │       └── style.css
│   ├── templates/
│   │   └── travel_app/
│   │       ├── travel_form.html
│   │       ├── travel_list.html
│   │       ├── travel_details.html
│   │       └── travel_confirm_delete.html
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   └── urls.py
│
├── manage.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Poojita327/Travel_Plan.git
```

### 2. Navigate to the project directory

```bash
cd Travel_Plan
```

### 3. Create a virtual environment

```bash
python -m venv env
```

### 4. Activate the virtual environment

Windows:

```bash
env\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Apply database migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 7. Run the development server

```bash
python manage.py runserver
```

Open your browser and visit:

```text
http://127.0.0.1:8000/travels/
```

## Learning Outcomes

Through this project, I practiced:

- Django project and application structure.
- Creating Django models and database migrations.
- Implementing CRUD operations.
- Working with Django ModelForms.
- Handling URL routing and views.
- Rendering dynamic data using Django templates.
- Applying custom CSS styling.
- Using Git and GitHub for version control.

## Author

**Poojita Kothagorla**

- GitHub: [Poojita327](https://github.com/Poojita327)
- Project Repository: [Travel_Plan](https://github.com/Poojita327/Travel_Plan)
