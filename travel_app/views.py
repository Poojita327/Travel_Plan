
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm

from .forms import TravelPlanForm
from .models import TravelPlan


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('travel_list')
    else:
        form = UserCreationForm()

    return render(
        request,
        'travel_app/register.html',
        {'form': form}
    )


@login_required
def create_travel(request):
    if request.method == 'POST':
        form = TravelPlanForm(request.POST)

        if form.is_valid():
            travel = form.save(commit=False)
            travel.user = request.user
            travel.save()
            return redirect('travel_list')
    else:
        form = TravelPlanForm()

    return render(
        request,
        'travel_app/travel_form.html',
        {'form': form}
    )


@login_required
def travel_list(request):
    travels = TravelPlan.objects.filter(user=request.user)

    return render(
        request,
        'travel_app/travel_list.html',
        {'travels': travels}
    )


@login_required
def travel_details(request, id):
    travel = get_object_or_404(
        TravelPlan,
        id=id,
        user=request.user
    )

    return render(
        request,
        'travel_app/travel_details.html',
        {'travel': travel}
    )


@login_required
def update_travel(request, id):
    travel = get_object_or_404(
        TravelPlan,
        id=id,
        user=request.user
    )

    if request.method == 'POST':
        form = TravelPlanForm(request.POST, instance=travel)

        if form.is_valid():
            form.save()
            return redirect('travel_list')
    else:
        form = TravelPlanForm(instance=travel)

    return render(
        request,
        'travel_app/travel_form.html',
        {'form': form}
    )


@login_required
def delete_travel(request, id):
    travel = get_object_or_404(
        TravelPlan,
        id=id,
        user=request.user
    )

    if request.method == 'POST':
        travel.delete()
        return redirect('travel_list')

    return render(
        request,
        'travel_app/travel_confirm_delete.html',
        {'travel': travel}
    )
