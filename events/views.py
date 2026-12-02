
import json
from django.shortcuts import render
from django.http import JsonResponse
from .models import Event, Registration
from django.views.decorators.csrf import csrf_exempt

# 1. View all events
def event_list(request):
    events = Event.objects.all()

    data = []

    for event in events:
        data.append({
            "id": event.id,
            "title": event.title,
            "description": event.description,
            "date": event.date.isoformat(),
            "venue": event.venue
        })

    return JsonResponse(data, safe=False)


# 2. View a single event
def event_detail(request, event_id):
    try:
        event = Event.objects.get(id=event_id)

        data = {
            "id": event.id,
            "title": event.title,
            "description": event.description,
            "date": event.date.isoformat(),
            "venue": event.venue
        }

        return JsonResponse(data)

    except Event.DoesNotExist:
        return JsonResponse(
            {"error": "Event not found"},
            status=404
        )


# 3. Register for an event
@csrf_exempt
def register_event(request):
    if request.method != "POST":
        return JsonResponse(
            {"error": "Only POST method is allowed"},
            status=405
        )

    try:
        data = json.loads(request.body)

        event_id = data.get("event_id")
        name = data.get("name")
        email = data.get("email")

        if not event_id or not name or not email:
            return JsonResponse(
                {"error": "All fields are required"},
                status=400
            )

        event = Event.objects.get(id=event_id)

        registration = Registration.objects.create(
            event=event,
            name=name,
            email=email
        )

        return JsonResponse({
            "message": "Registration successful",
            "registration_id": registration.id,
            "event": event.title,
            "name": registration.name,
            "email": registration.email
        }, status=201)

    except Event.DoesNotExist:
        return JsonResponse(
            {"error": "Event not found"},
            status=404
        )

    except (json.JSONDecodeError, ValueError):
        return JsonResponse(
            {"error": "Invalid request data"},
            status=400
        )
# 4. View registrations by email
def user_registrations(request):
    email = request.GET.get("email")

    if not email:
        return JsonResponse(
            {"error": "Email is required"},
            status=400
        )

    registrations = Registration.objects.filter(email=email)

    data = []

    for registration in registrations:
        data.append({
            "registration_id": registration.id,
            "event_id": registration.event.id,
            "event": registration.event.title,
            "name": registration.name,
            "email": registration.email
        })

    return JsonResponse(data, safe=False)
    # 5. Cancel a registration
@csrf_exempt
def cancel_registration(request, registration_id):
    if request.method != "DELETE":
        return JsonResponse(
            {"error": "Only DELETE method is allowed"},
            status=405
        )

    try:
        registration = Registration.objects.get(id=registration_id)
        registration.delete()

        return JsonResponse({
            "message": "Registration cancelled successfully"
        })

    except Registration.DoesNotExist:
        return JsonResponse(
            {"error": "Registration not found"},
            status=404
        )
        # 6. Home page
def home(request):
    return render(request, 'events/home.html')