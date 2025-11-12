from django.shortcuts import render
from django.http import HttpResponse
from shifts.models import Shift, Volunteer
import csv
from django.contrib.auth.decorators import login_required

@login_required
def report(request):
    shifts = Shift.objects.all().order_by('-created_at')
    return render(request, 'admin_dashboard/report.html', {'shifts': shifts})

@login_required
def export_csv(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="participation.csv"'
    writer = csv.writer(response)
    writer.writerow(['shift', 'user', 'status', 'applied_at'])
    for v in Volunteer.objects.select_related('shift', 'user').all():
        writer.writerow([v.shift.title, v.user.username, v.status, v.applied_at])
    return response
