
from ecoapp.views import user,signup,upload_image,get_all_users,get_user_profile,update_waste,waste_send
from django.urls import path
from django.contrib import admin
from django.conf.urls.static import static
from django.conf import settings


urlpatterns = [
      path('admin/', admin.site.urls),
       path("login/",user,name="user"),
       path("signup/",signup,name="signup"),
       path("upload/",upload_image,name="upload"),
       path("get_users/",get_all_users,name="get_users"),
       path("get_profile/",get_user_profile,name="get_profile"),
       path("update_waste/",update_waste,name="update_waste"),
       path("waste_send/",waste_send,name="waste_send")

]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
