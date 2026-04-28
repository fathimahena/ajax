from django.urls import path
from.import views

urlpatterns = [

    
    path('',views.page1,name='page1'),
    path('additem',views.additem,name='additem'),
    path('getitems',views.getitems,name='getitems'),
    path('additem',views.additem,name='additem'),
    path('edititem',views.edititem,name='edititem'),
    path('updateitem',views.updateitem,name='updateitem'),
    path('deleteitem',views.deleteitem,name='deleteitem'),
    
    
]