from django.shortcuts import render, redirect
from main.models import User, Voting, ActiveSession
from secrets import token_hex
from hashlib import sha256


def get_base_context(request, authenticated_now=False, deauthenticated_now=False):
    session_id = request.COOKIES.get('session_id')

    if deauthenticated_now:
        authenticated = False
    else:
        authenticated = session_id != None if not authenticated_now else True

    print(authenticated)

    context = {
        "authenticated": authenticated
    }

    return context


def index(request):
    session_id = request.COOKIES.get('session_id')

    if session_id != None:
        active_sessions = ActiveSession.objects.all()

        for session in active_sessions:
            if session.session_id == session_id:
                username = session.username

        return render(request, "index.html", get_base_context(request))

    return render(request, "index.html", get_base_context(request))


def get_login_page(request):
    return render(request, "login.html", get_base_context(request))


def get_register_page(request):
    return render(request, "register.html", get_base_context(request))


def register(request):
    name, password_1, password_2 = request.POST.get("login_val"), request.POST.get("password_val"), request.POST.get("password2_val")
    email = request.POST.get("email_val")

    if (name == None or (password_1 == None or password_2 == None)) or (password_1 != password_2):
        return get_register_page(request)
    user = User.objects.create(name=name, email=email, password_hash=sha256(password_1.encode()).hexdigest())
    user.save()

    return create_session(request, user.name)


def login(request):
    name, password_hash = request.POST.get("login_val"), sha256(request.POST.get("password_val").encode()).hexdigest()

    if name == None:
        return index(request)

    user = User.objects.filter(name=name).first()

    if password_hash != user.password_hash:
        return index(request)

    return create_session(request, user.name)


def logout(request):
    # response = render(request, "index.html", get_base_context(request, deauthenticated_now=True))
    response = redirect("index")
    ActiveSession.objects.filter(session_id=request.COOKIES["session_id"]).delete()
    response.delete_cookie("session_id")

    return response


def create_session(request, username):
    session_id = token_hex(16)

    new_session = ActiveSession(session_id=session_id, username=username)
    new_session.save()

    # response = render(request, "index.html", get_base_context(request, authenticated_now=True))
    response = redirect("index")
    response.set_cookie("session_id", session_id)

    print(session_id)

    return response


def create_voting(request):
    return render(request, "create-voting.html", get_base_context(request))
