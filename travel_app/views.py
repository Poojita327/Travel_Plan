from django.shortcuts import render, redirect,get_object_or_404
from .forms import TravelPlanForm
from .models import TravelPlan

def create_travel(request):
    if request.method == 'POST':
        form = TravelPlanForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('travel_list')
    else:
        form = TravelPlanForm()
    return render(request, 'travel_app/travel_form.html', {'form': form})

def travel_list(request):
    travels = TravelPlan.objects.all()
    return render(request, 'travel_app/travel_list.html',{'travels':travels})

def travel_details(request,id):
    travel=get_object_or_404(TravelPlan,id=id)
    return render(request,'travel_app/travel_details.html',{'travel':travel})

def update_travel(request, id):
    travel = get_object_or_404(TravelPlan, id=id)
    if request.method == 'POST':
        form = TravelPlanForm(request.POST, instance=travel)
        if form.is_valid():
            form.save()
            return redirect('travel_list')
    else:
        form = TravelPlanForm(instance=travel)
    return render(request,'travel_app/travel_form.html',{'form': form})

def delete_travel(request, id):
    travel = get_object_or_404(TravelPlan, id=id)
    if request.method == 'POST':
        travel.delete()
        return redirect('travel_list')
    return render(
        request,'travel_app/travel_confirm_delete.html',{'travel': travel})