from django.contrib import admin
from django.urls import path
from main.views import studentlar_view, rejalar_view, bajarilmagan_rejalar_view, bitiruvchilar_view, yangi_reja_view, \
    kattalar_view, bitiruvchi_rejalar_view, student_rejalar_view, reja_delete_confirm_view, reja_delete_view, home_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('studentlar/',studentlar_view),
    path('rejalar/', rejalar_view),
    path('bajarilmagan-rejalar/', bajarilmagan_rejalar_view),
    path('bitiruvchilar/', bitiruvchilar_view),
    path('rejalar/<int:reja_id>/delete/confirm/', reja_delete_confirm_view),
    path('rejalar/<int:reja_id>/delete/', reja_delete_view),
    path('yangi-rejalar/', yangi_reja_view),
    path('kattalar/', kattalar_view),
    path('bitiruvchi-rejalar/', bitiruvchi_rejalar_view),
    path('student-rejalar/', student_rejalar_view),
    path('', home_view),
]
