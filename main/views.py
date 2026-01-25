from django.shortcuts import render
from main.models import User, Voting, ActiveSessions
from django.http import HttpResponse
from secrets import token_hex


def index(request):
    session_id = request.COOKIES.get('session_id')

    if session_id != None:
        active_sessions = ActiveSessions.objects.get()
        
        if session_id in active_sessions.sessions:
            pass

    return render(request, "index.html")


def register(request):
    name, password_hash = request.GET.get("name"), request.GET.get("password_hash")

    if name == None or password_hash == None:
        return index(request)

    user = User.objects.create(name=name, password_hash=password_hash)
    user.save()

    return create_session(name, request)


def login(request):
    name, password_hash = request.GET.get("name"), request.GET.get("password_hash")

    if name == None or password_hash == None:
        return index(request)

    user = User.objects.filter(name=name).first()

    if password_hash != user.password_hash:
        return index(request)

    return create_cookie(get_token(user), request)


def create_session(login, request):
    response, token = HttpResponse(render(request, "index.html")), token_hex(16)
    print(token)
    response.set_cookie("session_id", token)

    try:
        active_sessions = ActiveSessions.objects.get()
    except ActiveSessions.DoesNotExist:
        active_sessions = ActiveSessions.objects.create(sessions=[])

    active_sessions.sessions.append(token)
    active_sessions.save()

    return response


def create_cookie(token, request):
    response = HttpResponse(render(request, "index.html"))
    response.set_cookie("session_id", token)

    return response


def get_token(user):
    session_record, _ = ActiveSessions.objects.get_or_create(id=user.id, defaults={'sessions': []})

    return session_record.sessions[0]


def create_voting(request):
    return render(request, "create-voting.html")
