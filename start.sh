

python manage.py migrate 
python manage.py collectstatic --noinput

# gunicorn yourprject_filename.wsgi:application --bind 0.0.0.$PORT
gunicorn jango_deploye.wsgi:application --bind 0.0.0.0:$PORT
