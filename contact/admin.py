from django.contrib import admin
from contact.models import Contact, Team,ContactForm

# Contact Admin
class ContactAdmin(admin.ModelAdmin):
    list_display = ('contact_icon', 'contact_title', 'contact_description')

admin.site.register(Contact, ContactAdmin)

# Team Admin
class TeamAdmin(admin.ModelAdmin):
    list_display = ('team_image', 'team_name', 'team_title', 'team_des')

admin.site.register(Team, TeamAdmin)

class ContactAdminForm(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'message')

admin.site.register(ContactForm, ContactAdminForm)
