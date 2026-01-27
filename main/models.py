from django.db.models import *


class User(Model):
    name = CharField(max_length=100, default="")
    password_hash = CharField(max_length=256, default="")

    email = EmailField(max_length=100, default="")


class Voting(Model):
    name = CharField(max_length=100, default="")
    user = CharField(max_length=100, default="")

    desc = CharField(max_length=250, default="")

    options = JSONField(default=dict, blank=True)


class ActiveSession(Model):
    session_id = CharField(max_length=256, default="")
    username = CharField(max_length=100, default="")