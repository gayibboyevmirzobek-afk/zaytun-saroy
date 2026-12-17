import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'zaytun_saroyi.settings')
application = get_wsgi_application()
