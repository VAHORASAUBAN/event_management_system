from django.contrib import admin
from .models import Event, RSVP, Review


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('title', 'organizer', 'location', 'start_time', 'is_public', 'created_at')
    search_fields = ('title', 'description', 'location', 'organizer__username')
    list_filter = ('is_public', 'created_at', 'start_time')
    readonly_fields = ('created_at', 'updated_at')


@admin.register(RSVP)
class RSVPAdmin(admin.ModelAdmin):
    list_display = ('event', 'user', 'status', 'created_at')
    search_fields = ('event__title', 'user__username')
    list_filter = ('status', 'created_at')
    readonly_fields = ('created_at', 'updated_at')


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('event', 'user', 'rating', 'created_at')
    search_fields = ('event__title', 'user__username', 'comment')
    list_filter = ('rating', 'created_at')
    readonly_fields = ('created_at', 'updated_at')
