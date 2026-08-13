from django.db import models
import os
def user_image_path(instance, filename):
    folder_name = instance.folder
    return f'{folder_name}/{filename}'  # relative path

class Usermodel(models.Model):
    username = models.CharField(max_length=100)
    email = models.EmailField(max_length=100)
    password = models.CharField(max_length=100)
    folder = models.CharField(max_length=100, default="general")
    count = models.IntegerField(default=0)
    image = models.ImageField(upload_to=user_image_path, blank=True, null=True)

    
    def __str__(self):

        return f'username:{self.username}, email:{self.email}, password:{self.password},count:{self.count},folder:{self.folder},image:{self.image}'                          