import os
from django.contrib.auth import get_user_model

USERNAME = os.environ.get("ADMIN_USER", "admin")
PASSWORD = os.environ.get("ADMIN_PASS", "admin123")
EMAIL = os.environ.get("ADMIN_EMAIL", "admin@example.com")

User = get_user_model()

if not User.objects.filter(username=USERNAME).exists():
    User.objects.create_superuser(USERNAME, EMAIL, PASSWORD)
    print("✔ Superuser created")
else:
    print("ℹ Superuser exists")
