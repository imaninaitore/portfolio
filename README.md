# Imani Naitore — Portfolio Website

A personal portfolio website built with **Django and Tailwind CSS** to showcase my background, skills, education, interests, and projects.

## About

This portfolio serves as a personal online presence where visitors can learn more about me, view my resume, explore my interests, and get in touch.

The design uses a **black and dark-green theme** with a technology-inspired background.

## Features

* Responsive homepage
* Personal introduction and profile picture
* About Me section
* Resume section
* Skills and areas of interest
* Contact page
* Social media links
* Responsive navigation bar
* Dark technology-inspired design
* Reusable Django templates using `base.html`

## Technologies Used

* **Python**
* **Django**
* **HTML5**
* **Tailwind CSS**
* **JavaScript**
* **Git & GitHub**

## Project Structure

```text
django-test/
│
├── manage.py
│
├── myapp/
│   ├── templates/
│   │   ├── base.html
│   │   ├── home.html
│   │   ├── about.html
│   │   ├── resume.html
│   │   └── contact.html
│   │
│   ├── views.py
│   ├── urls.py
│   └── models.py
│
├── static/
│   └── images/
│       ├── green-tech-waves.jpg
│       └── profile1.jpeg
│
└── README.md
```

## Pages

### Home

Introduces me with my name, role, profile picture, short description, and links to the About and Resume pages.

### About

Provides information about my background, interests, and areas I am interested in developing.

### Resume

Displays my education, technical skills, and areas of interest.

### Contact

Provides a contact form and links to my social platforms.

## Running the Project

Clone the repository:

```bash
git clone https://github.com/imaninaitore/portfolio.git
```

Move into the project directory:

```bash
cd portfolio
```

Create and activate a virtual environment:

```bash
python -m venv my_env
```

On Windows:

```bash
my_env\Scripts\activate
```

Install Django:

```bash
pip install django
```

Run migrations:

```bash
python manage.py migrate
```

Start the development server:

```bash
python manage.py runserver
```

Open the website at:

```text
http://127.0.0.1:8000/
```

## Author

**Imani Naitore**

Mechatronics Engineering Student & junior Developer in training

Interested in **software development, robotics, automation, and engineering**.
