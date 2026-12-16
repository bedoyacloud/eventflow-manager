from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login
from django.contrib.auth.models import Group
from django.utils.http import url_has_allowed_host_and_scheme
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from .forms import TicketForm
from .models import Event, Ticket


def event_list(request):
    events = Event.objects.all()
    return render(request, 'events/list.html', {'events': events})


def event_detail(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    return render(request, 'events/detail.html', {'event': event})


def register(request):
    next_url = request.POST.get("next") or request.GET.get("next", "")
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            group, _ = Group.objects.get_or_create(name="Customers")
            user.groups.add(group)
            login(request, user)
            if url_has_allowed_host_and_scheme(next_url, allowed_hosts={request.get_host()}):
                return redirect(next_url)
            return redirect("event_list")
    else:
        form = UserCreationForm()
    return render(request, "registration/register.html", {"form": form, "next": next_url})


@login_required
def book_ticket(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    tickets_sold = sum(
        t.quantity for t in event.ticket_set.filter(active=True))
    available = event.capacity - tickets_sold

    if request.method == "POST":
        form = TicketForm(request.POST)
        if form.is_valid():
            quantity = form.cleaned_data["quantity"]
            if quantity <= available:
                Ticket.objects.create(
                    event=event,
                    user=request.user,
                    quantity=quantity,
                    total_price=quantity * event.price,
                    active=True,
                    pay=False,
                )
                return redirect("event_detail", event_id=event.id)
    else:
        form = TicketForm()

    return render(request, "events/book.html", {"form": form, "event": event, "available": available})


@login_required
def my_bookings(request):
    bookings = Ticket.objects.filter(user=request.user)
    return render(request, "events/my_bookings.html", {"bookings": bookings})


@login_required
def cancel_ticket(request, ticket_id):
    ticket = get_object_or_404(Ticket, id=ticket_id, user=request.user)
    if request.method == "POST":
        ticket.active = False
        ticket.save()
        return redirect("my_bookings")
    return render(request, "events/cancel_ticket.html", {"ticket": ticket})
