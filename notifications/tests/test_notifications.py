import pytest
from django.contrib.auth import get_user_model
from notifications.models import Notification

User = get_user_model()

@pytest.mark.django_db
def test_notification_creation():
    u = User.objects.create_user(username='u2', password='password123')
    Notification.objects.create(user=u, message='Test')
    assert u.notifications.count() == 1

