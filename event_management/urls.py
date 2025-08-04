"""
URL configuration for event_management project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
from tasks.views import home, create_event,create_participant,create_category,view_task,update_event,update_category,update_participant, delete_event, delete_participant, delete_category,view_participants,view_category
# from debug_toolbar.toolbar import debug_toolbar_urls
# from debug_toolbar.toolbar import debug_toolbar_urls

urlpatterns = [
    path('admin/', admin.site.urls),
    path('home/',home , name='home'),
    path('create-event/', create_event,name='create-event'),
    path('create-participant/', create_participant, name='create-participant'),
    path('create-category/', create_category, name= 'create-category'),
    path('view-task/', view_task, name="view-task"),
    path('update-event/<int:id>/', update_event,name= 'update-event' ),
    path('update-category/<int:id>/', update_category,name= 'update-category' ),
    path('update-participant/<int:id>/', update_participant,name= 'update-participant' ),
    path('delete-event/<int:id>/', delete_event, name='delete-event'),
    path('delete-participant/<int:id>/', delete_participant, name='delete-participant'),
    path('delete-category/<int:id>/', delete_category, name='delete-category'),
    path('view-participants/',view_participants,name='view-participants'),
    path('view-category/',view_category,name='view-category')
    
]
