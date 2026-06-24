Endpoints:
GET/POST /api/wiki-pages/
GET/PATCH/PUT/DELETE /api/wiki-pages/<id>/
POST /api/wiki-pages/<id>/restore-revision/

Run:
pip install -r requirements.txt
python manage.py makemigrations wiki
python manage.py migrate
python manage.py test
python manage.py runserver
