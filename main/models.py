from django.db.models import *


class User(Model):
    name = CharField(max_length=100, default="")
    password_hash = CharField(max_length=256, default="")

    email = EmailField(max_length=100, default="")

    is_admin = BooleanField(default=False)


class Option(Model):
    text = CharField(max_length=100, default="")
    type = IntegerField(default=0)

    count = IntegerField(default=0)
    percentage = IntegerField(default=0)


class Voting(Model):
    name = CharField(max_length=100, default="")
    user = CharField(max_length=100, default="")

    voted_users = ManyToManyField(User)

    desc = CharField(max_length=250, default="")

    common_count = IntegerField(default=0)

    type = IntegerField(default=0)
    options = ManyToManyField(Option)


class ActiveSession(Model):
    session_id = CharField(max_length=256, default="")
    username = CharField(max_length=100, default="")
