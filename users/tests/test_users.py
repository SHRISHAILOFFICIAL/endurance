import pytest
from django.urls import reverse
from django.contrib.auth import get_user_model

User = get_user_model()

@pytest.mark.django_db
def test_register_and_login(client):
    url = reverse('register')
    resp = client.post(url, data={'username': 'u1', 'password1': 'password123', 'password2': 'password123', 'role': 'staff'})
    assert resp.status_code in (302, 301)
    # user created
    assert User.objects.filter(username='u1').exists()
