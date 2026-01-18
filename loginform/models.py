from django.db import models

class EmailAndPassword(models.Model):
    email = models.CharField(max_length=20)
    password = models.CharField(max_length=25)

class SavedInfo(models.Model):
    info_dic = models.TextField()
