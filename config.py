from dotenv import load_dotenv
import os
from sqlalchemy.engine import URL

load_dotenv()

SECRET_KEY = os.environ.get('SECRET_KEY', 'sisPruebaV1')

DATABASE_CONNECTION_URI = os.environ.get('DATABASE_URL')
if not DATABASE_CONNECTION_URI:
    user = os.environ.get('MYSQL_USER')
    password = os.environ.get('MYSQL_PASSWORD')
    host = os.environ.get('MYSQL_HOST', '127.0.0.1')
    port = os.environ.get('MYSQL_PORT', '3306')
    database = os.environ.get('MYSQL_DATABASE', 'siac_2_db')

    if not user or not password:
        raise RuntimeError(
            'Falta configurar la conexión a MySQL. Definí DATABASE_URL o '
            'MYSQL_USER y MYSQL_PASSWORD en el entorno o en el archivo .env. '
            'No uses root sin una contraseña/configuración MySQL válida.'
        )

    DATABASE_CONNECTION_URI = URL.create(
        'mysql+pymysql',
        username=user,
        password=password,
        host=host,
        port=int(port),
        database=database,
    ).render_as_string(hide_password=False)
