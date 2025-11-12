import pytest
from django.urls import reverse
from django.utils import timezone
from django.contrib.auth import get_user_model
from shifts.models import Shift

User = get_user_model()

@pytest.mark.django_db
def test_create_shift(client):
    user = User.objects.create_user(username='m1', password='password', role='manager')
    client.login(username='m1', password='password')
    url = reverse('shift_create')
    data = {
        'title': 'Weekend Help',
        'description': 'Busy weekend',
        'start_time': timezone.now(),
        'end_time': timezone.now(),
        'max_volunteers': 3
    }
    resp = client.post(url, data)
    assert resp.status_code in (302, 301)
    assert Shift.objects.filter(title='Weekend Help').exists()
