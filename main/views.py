from django.shortcuts import render, redirect
from django.http import JsonResponse

from secrets import token_hex
from hashlib import sha256
from json import load, loads, dumps

from main.models import *


def index(request):
    context = get_base_context(request)

    votings = Voting.objects.all()

    if request.session.get("searched_votings") is None:
        context["votings"] = votings
    else:
        searched_votings = request.session.pop("searched_votings")
        result_votings = []

        for voting_id in searched_votings:
            result_votings.append(Voting.objects.filter(id=voting_id).first())

        context["votings"] = result_votings

    context["page_title"] = "Главная"

    response = render(request, "index.html", context=context)

    return response


def get_user(session_id):
    session = ActiveSession.objects.filter(session_id=session_id).first()

    if session is None:
        return None
    
    user_id = session.user_id
    user = User.objects.filter(id=user_id).first()

    return user


def get_base_context(request):
    session_id = request.COOKIES.get("session_id")
    context = {}

    if session_id is None:
        context["logined_user"] = None

    else:
        user = get_user(session_id)
        context["logined_user"] = user

    return context


def get_login_page(request):
    context = get_base_context(request)
    context["page_title"] = "Вход"

    return render(request, "login.html", context)


def get_register_page(request):
    context = get_base_context(request)
    context["page_title"] = "Регистрация"

    return render(request, "register.html", context)


def get_create_voting_page(request):
    context = get_base_context(request)
    context["page_title"] = "Создание голосования"

    return render(request, "create-voting.html", context)


def get_complaint_page(request):
    context = get_base_context(request)

    context["votings"] = Voting.objects.all()
    context["users"] = User.objects.all()

    context["page_title"] = "Иосифу Виссарионовичу"

    return render(request, "complaint.html", context)


def get_complaints_page(request):
    user = get_user(request.COOKIES.get("session_id"))

    if user is None:
        return redirect(index)

    if not user.is_admin:
        return redirect(index)

    context = get_base_context(request)

    user_complaints, voting_complaints = UserComplaint.objects.all(), VotingComplaint.objects.all()

    for user_complaint in user_complaints:
        if user_complaint.user is None:
            user_complaint.delete()

    for voting_complaint in voting_complaints:
        if voting_complaint.voting is None:
            voting_complaint.delete()

    user_complaints, voting_complaints = UserComplaint.objects.all(), VotingComplaint.objects.all()

    context["user_complaints"], context["voting_complaints"] = user_complaints, voting_complaints

    context["page_title"] = "Доносы"

    return render(request, "complaints.html", context)


def get_user_profile_page(request):
    user_id = request.GET.get("user_id")
    user = User.objects.filter(id=user_id).first()

    if user is None:
        return redirect(index)
    
    context = get_base_context(request)

    context["logined_user"] = user

    return render(request, "user-profile.html", context)


def register(request):
    name, password_1, password_2 = request.POST.get("login_val"), request.POST.get("password_val"), request.POST.get("password2_val")
    email = request.POST.get("email_val")

    users_col_name, users_col_email = User.objects.filter(name=name), User.objects.filter(email=email)

    if name == "Anonymous":
        return get_register_page(request)

    if len(users_col_name) != 0 or len(users_col_email) != 0:
        return get_register_page(request)

    if (name is None or (password_1 is None or password_2 is None)) or (password_1 != password_2):
        return get_register_page(request)

    is_admin = False

    with open("main\\data\\admin_list.json", "r") as file:
        admin_list = load(file)

        is_admin = name in admin_list

    user = User.objects.create(name=name, email=email, password_hash=sha256(password_1.encode()).hexdigest(), is_admin=is_admin)
    user.voted_options.set([])

    user.save()

    return create_session(user.id)


def login(request):
    name, password = request.POST.get("login_val"), request.POST.get("password_val")

    if name is None:
        return get_login_page(request)

    user = User.objects.filter(name=name).first()

    if user is None:
        return redirect(login)

    password_hash = sha256(password.encode()).hexdigest()

    if password_hash != user.password_hash:
        return get_login_page(request)

    return create_session(user.id)


def logout(request):
    session_id = request.COOKIES.get("session_id")

    response = redirect(index)
    response.delete_cookie("session_id")

    ActiveSession.objects.filter(session_id=session_id).delete()

    return response


def create_session(user_id):
    session_id = token_hex(16)

    new_session = ActiveSession(session_id=session_id, user_id=user_id)
    new_session.save()

    response = redirect(index)
    response.set_cookie("session_id", session_id)

    return response


def create_voting(request):
    data = loads(request.body.decode("utf-8"))
    session_id = request.COOKIES.get("session_id")

    user = get_user(session_id)

    if user is None:
        username = "Anonymous"
    else:
        username = user.name
 
    options_for_curr_voting = []

    for option in data["options"]:
        new_option = Option.objects.create(type=data["type"], text=option)
        options_for_curr_voting.append(new_option)

    new_voting = Voting.objects.create(name=data["name"], desc=data["desc"], username=username, type=data["type"], anon=data["type_anon"])

    new_voting.options.set(options_for_curr_voting)
    new_voting.voted_users.set([])
    new_voting.comments.set([])

    return redirect(index)


def delete_voting(request):
    user = get_user(request.COOKIES.get("session_id"))

    if user is None:
        redirect(index)

    if not user.is_admin:
        redirect(index)

    voting_id = request.POST.get("voting_id")

    voting = Voting.objects.filter(id=voting_id).first()
    voting.delete()

    return redirect(index)


def delete_voting_by_complaint(request):
    user = get_user(request.COOKIES.get("session_id"))

    if user is None:
        redirect(index)

    if not user.is_admin:
        redirect(index)

    voting_id = request.POST.get("voting_id")

    voting = Voting.objects.filter(id=voting_id).first()
    voting.delete()

    return redirect(get_complaints_page)

def delete_user_by_complaint(request):
    user_id = request.POST.get("user_id")

    if user_id is None:
        return redirect(get_complaints_page)

    User.objects.filter(id=user_id).delete()

    return redirect(get_complaints_page)


def vote(request):
    session_id = request.COOKIES.get("session_id")
    curr_session = ActiveSession.objects.filter(session_id=session_id).first()

    voting_id, options_id = request.POST.get("voting_id"), request.POST.getlist("option_id")
    voting = Voting.objects.filter(id=voting_id).first()

    options = []

    for id in options_id:
        options.append(voting.options.filter(id=id).first())

    voted_users = voting.voted_users.all()

    if curr_session is not None:
        curr_user = get_user(session_id)

        if curr_user in voted_users:
            if voting.type == 0:
                option = options[0]

                for old_option in curr_user.voted_options.all():
                    if old_option in voting.options.all():
                        old_option.count -= 1
                        old_option.save()

                        curr_user.voted_options.remove(old_option)

                curr_user.voted_options.add(option)

                option.count += 1
                option.save()

            elif voting.type == 1:
                old_options = []

                for old_option in curr_user.voted_options.all():
                    if old_option in voting.options.all():
                        if old_option not in options:
                            curr_user.voted_options.remove(old_option)

                            old_option.count -= 1
                            old_option.save()
                        
                        else:
                            old_options.append(old_option)

                for option in options:
                    if option in old_options:
                        continue

                    curr_user.voted_options.add(option)

                    option.count += 1
                    option.save()

        else:
            if voting.type == 0:
                option = options[0]

                curr_user.voted_options.add(option)

                option.count += 1
                option.save()

                voting.common_count += 1
                voting.save()

            elif voting.type == 1:
                for option in options:
                    curr_user.voted_options.add(option)

                    option.count += 1
                    option.save()

                voting.common_count += 1
                voting.save()

            voting.voted_users.add(curr_user)

    for voting_option in voting.options.all():
        voting_option.percentage = int(voting_option.count / voting.common_count * 100) if voting.common_count != 0 else 0
        voting_option.save()

    return redirect(index)


def search(request):
    search_request = request.POST.get("seraching_text")
    votings, searched_votings = Voting.objects.all(), []

    for voting in votings:
        if search_request in voting.name or search_request in voting.desc or search_request in voting.username:
            searched_votings.append(voting.id)
            continue

        for option in voting.options.all():
            if search_request in option.text:
                searched_votings.append(voting.id)
                break

    request.session["searched_votings"] = searched_votings

    return redirect(index)


def complaint(request):
    complaint_type = request.POST.get("complaint_type")
    text = request.POST.get("complaint_text")

    voting_id, user_id = request.POST.get("voting"), request.POST.get("user")

    if text is None or (voting_id is None and user_id is None) or (complaint_type != "user" and complaint_type != "voting"):
        return redirect(get_complaint_page)

    if voting_id is not None:
        voting = Voting.objects.filter(id=int(voting_id)).first()

        if voting is None:
            return redirect(get_complaint_page)

        VotingComplaint.objects.create(text=text, voting=voting)

    if user_id is not None:
        user = User.objects.filter(id=int(user_id)).first()

        if user is None:
            return redirect(get_complaint_page)

        UserComplaint.objects.create(text=text, user=user)

    return redirect(get_complaint_page)


def delete_user_complaint(request):
    complaint_id = request.POST.get("complaint_id")

    if complaint_id is None:
        return redirect(get_complaints_page)

    complaint = UserComplaint.objects.filter(id=complaint_id).first()

    if complaint is not None:
        complaint.delete()

    return redirect(get_complaints_page)


def delete_voting_complaint(request):
    complaint_id = request.POST.get("complaint_id")

    if complaint_id is None:
        return redirect(get_complaints_page)

    complaint = VotingComplaint.objects.filter(id=complaint_id).first()

    if complaint is not None:
        complaint.delete()

    return redirect(get_complaints_page)


def add_comment(request):
    session_id = request.COOKIES.get("session_id")
    
    voting_id = request.POST.get("voting_id")
    text = request.POST.get("comment_text")

    user = get_user(session_id)

    if voting_id is None or text is None:
        return redirect(index)
    
    new_comment = Message.objects.create(author=user, message=text)
    new_comment.save()

    voting = Voting.objects.filter(id=voting_id).first()
    voting.comments.add(new_comment)

    return redirect(index)


def get_comments_json(request):
    comments = dict()
    votings = Voting.objects.all()

    for voting in votings:
        comments[voting.id] = []

        for comment in voting.comments.all():
            if comment.author is not None:
                author_name = comment.author.name
            else:
                author_name = "Anonymous"

            comments[voting.id].append([author_name, comment.message])

    return JsonResponse(comments)
