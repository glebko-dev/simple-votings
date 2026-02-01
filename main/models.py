from django.db.models import *


class Option(Model):
    text = CharField(max_length=100, default="")
    type = IntegerField(default=0)

    count = IntegerField(default=0)
    percentage = IntegerField(default=0)


class User(Model):
    name = CharField(max_length=100, default="")
    password_hash = CharField(max_length=256, default="")

    email = EmailField(max_length=100, default="")

    voted_options = ManyToManyField(Option)

    is_admin = BooleanField(default=False)


class Message(Model):
    author = ForeignKey(User, on_delete=SET_NULL, null=True)
    message = CharField(max_length=250)


class Voting(Model):
    name = CharField(max_length=100, default="")
    desc = CharField(max_length=250, default="")

    anon = IntegerField(default=0)

    username = CharField(max_length=100, default="")
    voted_users = ManyToManyField(User)

    common_count = IntegerField(default=0)

    type = IntegerField(default=0)
    options = ManyToManyField(Option)

    comments = ManyToManyField(Message)


class ActiveSession(Model):
    session_id = CharField(max_length=256, default="")
    user_id = IntegerField(default="")


class UserComplaint(Model):
    user = ForeignKey(User, on_delete=SET_NULL, null=True)
    text = CharField(max_length=250, default="")


class VotingComplaint(Model):
    voting = ForeignKey(Voting, on_delete=SET_NULL, null=True)
    text = CharField(max_length=250, default="")
