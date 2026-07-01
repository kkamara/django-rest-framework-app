# django-rest-framework-app

This repository follows Tomi Tokko's course Python Backend Web Development Course at https://www.youtube.com/watch?v=jBzwzrDvZ18 .

* [Requirements](#requirements)

* [Installation](#installation)

    * [Setup Admin User](#setup-admin-user)

* [Usage](#usage)

* [API Docs](#api-docs)

* [Django Shell](#django-shell)

* [Cache View Templates](#cache-view-templates)

## Requirements

* [Tested using Python 3.13](https://www.python.org)

## Installation

```bash
pip install virtualenv && \
  virtualenv env && \
  source env/bin/activate

python manage.py makemigrations
python manage.py migrate
```

#### Setup Admin User

```bash
# Create admin user
export DJANGO_SUPERUSER_PASSWORD=secret

python manage.py createsuperuser \
  --no-input \
  --username admin \
  --email admin@example.com
```

There is an API request [here](#api-docs) to login and get an API token. Or you can run the following command...

```bash
# Create & retrieve auth token with django-rest-framework
python manage.py drf_create_token admin
```

## Usage

```bash
python manage.py runserver
# http://localhost:8000
```

## API Docs

The [Postman](https://www.postman.com/downloads/) API documentation for this project is [here](./django-rest-framework-app.postman_collection.json). Import this collection into your Postman client.

## Django Shell

```bash
python manage.py shell
```

## Cache View Templates

```bash
python manage.py collectstatic
```
