


from django.shortcuts import render, redirect
from django.http import HttpResponse
from tasks.form import ParticipantForm, CategoryForm, EventModelForm
from django.contrib import messages
from tasks.models import Event, Participant,Category
from datetime import date
from django.db.models import Q, Count
from django.utils import timezone


def home(request):
    now = timezone.now().date()
    type_param = request.GET.get('type', 'all')  
    events = Event.objects.all()
    query = request.GET.get('q')

    
    if type_param == 'up':
        events = Event.objects.filter(date__gte=now)
    elif type_param == 'pa':
        events = Event.objects.filter(date__lt=now)
    elif type_param =='totalE':
        events = Event.objects.all()
    else:
        events = Event.objects.filter(date = now)


    if query:
        events = events.filter(
        Q(name__icontains=query) | Q(location__icontains=query)
    )


   
    counts = Event.objects.aggregate(
        totalE=Count('name'),
        up=Count('name', filter=Q(date__gte=now)),
        pa=Count('name', filter=Q(date__lt=now))
    )

    x = Participant.objects.aggregate(parti=Count('name'))

    context = {
        'events': events,
        'x': x,
        'counts': counts
    }

    return render(request, "event.html", context)


def create_event(request):
    form = EventModelForm()

    if request.method == "POST":
        form = EventModelForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Event Created Successfully")
            return redirect('create-event')

    context = {"form": form}
    return render(request, "event_form.html", context)

def update_event(request,id):
    event = Event.objects.get(id = id)
    form = EventModelForm(instance=event)

    if request.method == "POST":
        form = EventModelForm(request.POST, instance=event)
        if form.is_valid():
            form.save()
            messages.success(request, "Event Created Successfully")
            return redirect('update-event', id=event.id)

    context = {"form": form}
    return render(request, "event_form.html", context)


def create_participant(request):
    form = ParticipantForm()

    if request.method == "POST":
        form = ParticipantForm(request.POST)
        if form.is_valid():
            print("form is valid")
            form.save()
            messages.success(request, "Participant Added Successfully")
            return redirect('create-participant')

    context = {"form": form}
    return render(request, "participant_form.html",context)


def update_participant(request,id):
    participant = Participant.objects.get(id = id)
    form = ParticipantForm(instance=participant)

    if request.method == "POST":
        form = ParticipantForm(request.POST,instance=participant)
        if form.is_valid():
            
            form.save()
            messages.success(request, "Participant Added Successfully")
            return redirect('update-participant',id = participant.id)

    context = {"form": form}
    return render(request, "participant_form.html",context)


def create_category(request):
    form = CategoryForm()

    if request.method == "POST":
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Category Created Successfully")
            return redirect('create-category')

    context = {"form": form}
    return render(request, "category_form.html", context)

def update_category(request,id):
    category = Category.objects.get(id = id)
    form = CategoryForm(instance=category)

    if request.method == "POST":
        form = CategoryForm(request.POST, instance=category)
        if form.is_valid():
            form.save()
            messages.success(request, "Category Created Successfully")
            return redirect('update-category',id = category.id)

    context = {"form": form}
    return render(request, "category_form.html", context)




def delete_event(request,id):
    if request.method == 'POST':
        event = Event.objects.get(id = id)
        event.delete()
        messages.success(request, 'Event Deleted Successfully')
        return redirect('home')
    

def delete_category(request,id):
    if request.method == 'POST':
        category = Category.objects.get(id = id)
        category.delete()
        messages.success(request, 'Event Deleted Successfully')
        return redirect('home')


def delete_participant(request,id):
    if request.method == 'POST':
        participant = Participant.objects.get(id = id)
        participant.delete()
        messages.success(request, 'Event Deleted Successfully')
        return redirect('home')
    



def view_task(request):
    tasks = Event.objects.all()
    return render(request, "show_task.html", {"tasks": tasks})


def view_participants(request):
    tasks = Participant.objects.all()
    return render(request, "show_participants.html", {"tasks": tasks})

def view_category(request):
    tasks = Category.objects.all()
    return render(request, "show_category.html", {"tasks": tasks})
