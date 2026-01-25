from django.shortcuts import render
from main.models import User, Voting, ActiveSessions
from django.http import HttpResponse
from secrets import token_hex


def index(request):
    session_id = request.COOKIES.get('session_id')

    if session_id != None:
        active_sessions = ActiveSessions.objects.get()
        
        if session_id in active_sessions.sessions:
            print(1)

    return render(request, "index.html")


def register(request):
    name, password_hash = request.GET.get("name"), request.GET.get("password_hash")
    
    if name == None or password_hash == None:
        return index(request)

    user = User.objects.create(name=name, password_hash=password_hash)
    user.save()

    return create_session()


def login(request):
    name, password_hash = request.GET.get("name"), request.GET.get("password_hash")

    if name == None or password_hash == None:
        return index(request)

    user = User.objects.filter(name=name).first()

    print(name, user.name)
    print(password_hash, user.password_hash)

    if password_hash == user.password_hash:
        print(11)
        return create_session()

    return index(request)


def create_session():
    response, token = HttpResponse(), token_hex(16)
    response.set_cookie("session_id", token)

    try:
        active_sessions = ActiveSessions.objects.get()
    except ActiveSessions.DoesNotExist:
        active_sessions = ActiveSessions.objects.create(sessions=[])

    active_sessions.sessions.append(token)

    active_sessions.save()

    return response


def create_voting(request):
    return render(request, "create-voting.html")
