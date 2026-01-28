from django.shortcuts import render, redirect
from main.models import *
from secrets import token_hex
from hashlib import sha256
from json import loads


def get_base_context(request, authenticated_now=False, deauthenticated_now=False):
    session_id = request.COOKIES.get("session_id")

    if deauthenticated_now:
        authenticated = False
    else:
        authenticated = session_id != None if not authenticated_now else True

    context = {
        "authenticated": authenticated
    }

    return context


def index(request):
    session_id = request.COOKIES.get("session_id")
    session = ActiveSession.objects.filter(session_id=session_id).first()

    if session == None:
        base_context = get_base_context(request, deauthenticated_now=True)
        response = render(request, "index.html", base_context)
        response.delete_cookie("session_id")
    else:
        base_context = get_base_context(request)
        response = render(request, "index.html", base_context)

    votings = Voting.objects.all()
    base_context["votings"] = votings

    return response


def get_login_page(request):
    return render(request, "login.html", get_base_context(request))


def get_register_page(request):
    return render(request, "register.html", get_base_context(request))


def get_create_voting_page(request):
    return render(request, "create-voting.html", get_base_context(request))


def register(request):
    name, password_1, password_2 = request.POST.get("login_val"), request.POST.get("password_val"), request.POST.get("password2_val")
    email = request.POST.get("email_val")

    users_col_name, users_col_email = User.objects.filter(name=name), User.objects.filter(email=email)

    if len(users_col_name) != 0 or len(users_col_email) != 0:
        return get_register_page(request)

    if (name == None or (password_1 == None or password_2 == None)) or (password_1 != password_2):
        return get_register_page(request)

    user = User.objects.create(name=name, email=email, password_hash=sha256(password_1.encode()).hexdigest())
    user.save()

    return create_session(user.name)


def login(request):
    name, password_hash = request.POST.get("login_val"), sha256(request.POST.get("password_val").encode()).hexdigest()

    if name == None:
        return get_login_page(request)

    user = User.objects.filter(name=name).first()

    if password_hash != user.password_hash:
        return get_login_page(request)

    return create_session(user.name)


def logout(request):
    response = redirect("index")
    ActiveSession.objects.filter(session_id=request.COOKIES.get("session_id")).delete()
    response.delete_cookie("session_id")

    return response


def create_session(username):
    session_id = token_hex(16)

    new_session = ActiveSession(session_id=session_id, username=username)
    new_session.save()

    response = redirect("index")
    response.set_cookie("session_id", session_id)

    return response


def create_voting(request):
    data = loads(request.body.decode("utf-8"))
    session_id = request.COOKIES.get("session_id")

    if session_id != None:
        session = ActiveSession.objects.all().filter(session_id=session_id).first()
        user = session.username
    else:
        user = "Anonymous"
 
    options_for_curr_voting = []

    for option in data["options"]:
        new_option = Option.objects.create(type=int(option[0]), text=option[1])
        options_for_curr_voting.append(new_option)

    new_voting = Voting.objects.create(name=data["name"], desc=data["desc"], user=user, type=int(data["options"][0][0]))

    new_voting.options.set(options_for_curr_voting)
    new_voting.voted_users.set([])

    return redirect("index")


def vote(request):
    session_id = request.COOKIES.get("session_id")
    curr_session = ActiveSession.objects.filter(session_id=session_id).first()

    if curr_session != None:
        curr_username = curr_session.username

    voting_name, options_names = request.POST.get("voting"), request.POST.getlist("option")

    voting = Voting.objects.filter(name=voting_name).first()
    options = voting.options.filter(text__in=options_names)

    voted_users = voting.voted_users.all()

    if curr_username in voted_users:
        return redirect(index)

    for option in voting.options.all():
        if option in options:
            option.count += 1
            option.save()

            voting.common_count += 1
            voting.save()

        try:
            option.percentage = int(option.count / voting.common_count * 100)
        except ZeroDivisionError:
            option.percentage = 0

        option.save()

    voting.voted_users.add(curr_username)

    return redirect(index)
