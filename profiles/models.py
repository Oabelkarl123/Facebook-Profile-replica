from django.db import models


class Profile(models.Model):
    full_name = models.CharField(max_length=100)
    bio = models.CharField(max_length=160, blank=True)
    works_at = models.CharField(max_length=100, blank=True)
    studied_at = models.CharField(max_length=100, blank=True)
    lives_in = models.CharField(max_length=100, blank=True)
    profile_picture = models.ImageField(upload_to="profile_pics/", blank=True, null=True)

    def __str__(self):
        return self.full_name
