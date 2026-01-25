from django.db.models import *


class User(Model):
    name = CharField(max_length=100)
    password_hash = CharField(max_length=256)


class Voting(Model):
    name = CharField(max_length=100)
    desc = CharField(max_length=250)
    options = JSONField(default=dict, blank=True)


class ActiveSessions(Model):
    sessions = JSONField(default=dict, blank=True)