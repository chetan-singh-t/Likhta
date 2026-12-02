# Likhta

Likhta is a simple blogging and social platform built with Django. Users can
register, write posts with an optional photo, and interact through likes and
comments.

## Features
- User registration and login (with email)
- Create, edit and delete your own posts
- Optional image upload on posts
- Like and unlike posts
- Comment on posts, like comments, and delete your own comments
- Responsive UI with automatic light/dark mode

## Tech Stack
- Python, Django
- SQLite
- HTML, CSS

## Setup

1. Clone the repository
   git clone https://github.com/chetan-singh-t/Likhta.git
   cd REPO

2. Create and activate a virtual environment
   python -m venv venv
   venv\Scripts\activate        (Windows)
   source venv/bin/activate     (Linux/Mac)

3. Install dependencies
   pip install -r requirements.txt

4. Set a secret key (optional for local development)
   set SECRET_KEY=your-secret-key        (Windows)
   export SECRET_KEY=your-secret-key     (Linux/Mac)

5. Run migrations and create an admin user
   python manage.py migrate
   python manage.py createsuperuser

6. Start the server
   python manage.py runserver

Open http://127.0.0.1:8000 in your browser.

## Project Structure
- LikhtaApp/ : models, views, forms and URLs
- templates/ : HTML templates
- static/ : CSS and images
- media/ : user-uploaded images (not tracked in git)

## License
MIT
