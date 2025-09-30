# Create First Django Project

- 1.  Make a new project folder

```sh
mkdir main_project
cd main_project
```

2. Create a virtual environment inside the project folder

```sh
python -m venv venv
python3 -m venv venv
```

3. Active the virtual environment

```sh
Windows: venv/Scripts/activate
Linux/MacOS: source venv/bin/activate
```

4. Install Django inside project folder

```sh
pip install django
pip3 install django
```

5. Create Start the Django Project

```sh
django-admin startproject config .
```

6. Run your project

```sh
python manage.py runserver
```

# Understanding projects config files

1. **init**.py

- Makes the directory as a python pacakge
- Allowing imports from the config module

2. asgi.py

- ASGI(Asynchronous Server Gateway Interface) configuration file
- used to run Django with asynchronous servers, handling real-time features like WebSockets

3. settings.py

- Main configuration file for the Django project, including setting for database, installed apps, middleware, and others configurations.
- Defines the URL patterns for the project, routing incoming requests to the appropriate views

4. wsgi.py

- WSGI(Web Server Gateway Interface) configuration file
- Used to run Djangon with tradional synchronous servers, commonly used in production deployment.

# Create Your First App

1. Inside the project directory, use the startapp command to add apps

```sh
python manage.py startapp myapp
```

2. Add myapp in settings

```python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'myapp'
]
```

3. Configure Settings and URLs

```python
#config/urls.py
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('myapp.urls')),
]
```

4. For Pycharm set Interpreter

- Go to Setting->Project->Python Interpreter.
- Select the interpreter from the venv folder (venv/bin/python on macOS/Linux or venv\Scripts\python.exe on Windows)

## App Files Definitions

- \*\* **init** \*\*.py: Marks the directory as a python package, allowing Django to treat it as app.
- **admin.py:** Registers models with the Django admin interface, enabling their management through the Django admin site.
- **apps.py:** Configuration files for the app; it defines app-specific settings and configuration.
- **models.py:** Defines the database models(i.e., tables) for the app, using Django's ORM to map Python classes to database tables
- **tests.py:** Contains test cases for the app, enabling automated testing of the app's functionality.
- **urls.py:** Defines URL patterns specific to this app, routing requests to appropriate views within the app.
- **views.py:** Contains view functions or classes that handle requests and return responses,linking templates and models for the app.
- **migrations:** Folder containing migration files, which track changes to the database schema for the app
- **templates:** Folder to store HTML templates spcific to this app, used for rendering views.

# Django Project vs App

| Aspect      | Project                                           | App                                      |
| ----------- | ------------------------------------------------- | ---------------------------------------- |
| Definition  | Entire web application container                  | Specific module of functionality         |
| Purpose     | Manages settings and configurations               | Handles specific features like blog/auth |
| Scope       | Contains all apps and settings                    | Focused on a single feature              |
| Reusability | Not reusable across projects                      | Reusable in multiple projects            |
| Example     | A Django site containing blog, user, payment apps | Blog app, user app, payment app          |

# Create Your View & Route

- Create Your First Views in Views file

```python
def home(request)
    return HttpResponse("Hello, Django")
```

- Create Your First App urls Route

```python
from django.urls import path
from . import views
urlpatterns = [
    path('/', views.home)
]
```

- How This App is Running

Request -> URL/Routes -> View -> Response

Client (HTTP Request)<----->(HTTP Response) Server

# Create Your First HTML Template and Render

- Render My First HTML file

```python
from django.shortcuts import render

def home(request):
    return render(request, 'home.html')
```

- Create a home.html file inside template folder

```python
<h1>Welcome to my My Django Site!</h1>
```

- Active the virtual environment
- Run the project again

# Project Re-Setup

1. Generate a Requirements File

```python
- venv/Scripts/activate (Windows)
- source venv/bin/activate (macOS/Linux)
- pip freeze > requirements.txt
```

2. Delete the old Virtual Environment

```python
deactivate
```

3. Create a New Virtula Environment

```python
python -m venv venv
python3 -m venv venv
```

4. Activate the New Virtual Environment

```python
- venv/Scripts/activate (Windows)
- source venv/bin/activate (macOS/Linux)
```

5. Install Dependencies from requirements.txt

```python
pip install -r requirements.txt
```

6. Run Your Project

```python
python manage.py runserver
python3 manage.py runserver
```
