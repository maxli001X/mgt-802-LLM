import os
from django.core.asgi import get_asgi_application
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'case_interview_simulator.settings')
application = get_asgi_application()
# Channels routing will be added later