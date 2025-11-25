from .base import *

DEBUG = env.bool('DEBUG',default=True)

# ALLOWED_HOSTS = env.list('DEBUG',default=['*'])
ALLOWED_HOSTS = env.list('ALLOWED_HOSTS',default=["*"])


CORS_ALLOW_ALL_ORIGINS=True