from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Shift, Volunteer
from django import forms
from django.contrib import messages
from django.urls import reverse

class ShiftForm(forms.ModelForm):
    class Meta:
        model = Shift
        fields = ('title', 'description', 'start_time', 'end_time', 'max_volunteers')

@login_required
def shift_list(request):
    shifts = Shift.objects.all().order_by('start_time')
    return render(request, 'shifts/shift_list.html', {'shifts': shifts})

@login_required
def shift_create(request):
    if not request.user.is_manager() and not request.user.is_superuser:
        messages.error(request, "Only managers can create shifts.")
        return redirect('shift_list')
    if request.method == 'POST':
        form = ShiftForm(request.POST)
        if form.is_valid():
            shift = form.save(commit=False)
            shift.created_by = request.user
            shift.save()
            messages.success(request, "Shift created.")
            return redirect('shift_list')
    else:
        form = ShiftForm()
    return render(request, 'shifts/shift_create.html', {'form': form})

@login_required
def shift_detail(request, pk):
    shift = get_object_or_404(Shift, pk=pk)
    user_vol = Volunteer.objects.filter(user=request.user, shift=shift).first()
    volunteers = shift.volunteers.all()
    return render(request, 'shifts/shift_detail.html', {'shift': shift, 'user_vol': user_vol, 'volunteers': volunteers})

@login_required
def volunteer_apply(request, pk):
    shift = get_object_or_404(Shift, pk=pk)
    if Volunteer.objects.filter(user=request.user, shift=shift).exists():
        messages.info(request, "You already applied.")
        return redirect('shift_detail', pk=pk)
    Volunteer.objects.create(user=request.user, shift=shift)
    messages.success(request, "Applied for shift.")
    return redirect('shift_detail', pk=pk)

@login_required
def volunteer_approve(request, pk, vol_id):
    shift = get_object_or_404(Shift, pk=pk)
    if not request.user.is_manager() and not request.user.is_superuser and shift.created_by != request.user:
        messages.error(request, "Only manager/creator can approve.")
        return redirect('shift_detail', pk=pk)
    vol = get_object_or_404(Volunteer, pk=vol_id, shift=shift)
    vol.status = 'approved'
    vol.save()
    messages.success(request, f"{vol.user.username} approved.")
    # create notification (handled by signals or model - we'll create notification in notifications app if connected)
    return redirect('shift_detail', pk=pk)
