# create_user_details.py

import os
import django

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'MyNewProject.settings')  # your settings module
django.setup()

# Now you can import models
from core.models import UserDetails
from django.contrib.auth import get_user_model

User = get_user_model()

# Get the user
user = User.objects.get(username='mukesh')

# Create UserDetails
details, created = UserDetails.objects.get_or_create(
    user=user,
    defaults={
        'first_name': 'Mukesh',
        'last_name': 'Kumar',
        'email': 'mukesh@gmail.com',
        'phone': '9876543210',
        'address': 'Delhi, India',
        'profession': 'Developer'
        
        
    }
)

print(f"Details created? {created}")
print(user.details.phone)
