# Social Media Posts App

This Django app provides functionality for managing social media posts. It supports CRUD (Create, Read, Update, Delete) operations, allowing users to create new posts, view existing posts, edit them, and delete posts with a confirmation step.

## Features

- List all social media posts
- Create a new post
- Edit an existing post
- Delete a post with a verification screen

## Installation

1. Add `social_media_posts` to your `INSTALLED_APPS` in the Django settings file.
2. Run the migrations to create the necessary database tables:
   ```
   python manage.py migrate
   ```
3. Create a superuser to access the Django admin interface:
   ```
   python manage.py createsuperuser
   ```
4. Start the development server:
   ```
   python manage.py runserver
   ```

## Usage

- Access the app through the Django admin interface to manage posts.
- Use the provided templates to interact with the app's features.

## Contributing

Feel free to submit issues or pull requests to improve the app.