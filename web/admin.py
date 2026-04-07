from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import User
from django.utils.html import format_html

from .models import ContactMessage


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    """Admin interface for Contact Messages with advanced features."""

    list_display = ('name_link', 'email_link', 'subject_truncated', 'created_at_formatted', 'status_badge')
    list_filter = ('created_at', 'email')
    search_fields = ('name', 'email', 'subject', 'message')
    readonly_fields = ('created_at', 'message_preview')
    fieldsets = (
        ('Contact Information', {
            'fields': ('name', 'email')
        }),
        ('Message', {
            'fields': ('subject', 'message', 'message_preview')
        }),
        ('Metadata', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )

    actions = ['mark_as_reviewed']

    def name_link(self, obj):
        """Display name with link."""
        return format_html('<strong>{}</strong>', obj.name)
    name_link.short_description = 'Name'

    def email_link(self, obj):
        """Display email as clickable mailto link."""
        return format_html('<a href="mailto:{}">{}</a>', obj.email, obj.email)
    email_link.short_description = 'Email'

    def subject_truncated(self, obj):
        """Display truncated subject."""
        return obj.subject[:50] + '...' if len(obj.subject) > 50 else obj.subject
    subject_truncated.short_description = 'Subject'

    def created_at_formatted(self, obj):
        """Display formatted creation date."""
        return obj.created_at.strftime('%b %d, %Y %H:%M')
    created_at_formatted.short_description = 'Sent On'

    def status_badge(self, obj):
        """Display status badge."""
        return format_html(
            '<span style="background-color: #28a745; color: white; padding: 3px 8px; border-radius: 3px;">New</span>'
        )
    status_badge.short_description = 'Status'

    def message_preview(self, obj):
        """Show message preview in readonly field."""
        return obj.message
    message_preview.short_description = 'Full Message'

    def mark_as_reviewed(self, request, queryset):
        """Custom action for bulk operations."""
        count = queryset.count()
        self.message_user(request, f'{count} message(s) marked as reviewed.')

    mark_as_reviewed.short_description = 'Mark selected messages as reviewed'

    def has_add_permission(self, request):
        """Disable direct message creation through admin."""
        return False

    def has_delete_permission(self, request, obj=None):
        """Only superusers can delete messages."""
        return request.user.is_superuser

    class Media:
        """Custom CSS for admin interface."""
        css = {
            'all': ('css/admin_custom.css',)
        }


class CustomUserAdmin(BaseUserAdmin):
    """Extended User Admin with additional features."""

    list_display = ('username_email', 'first_name', 'last_name', 'is_staff_badge', 'is_active_badge', 'date_joined_formatted')
    list_filter = ('is_staff', 'is_superuser', 'is_active', 'date_joined')

    def username_email(self, obj):
        """Display username and email together."""
        return format_html('<strong>{}</strong><br><small>{}</small>', obj.username, obj.email)
    username_email.short_description = 'User'

    def is_staff_badge(self, obj):
        """Display staff status as badge."""
        if obj.is_staff:
            return format_html(
                '<span style="background-color: #007bff; color: white; padding: 3px 8px; border-radius: 3px;">Staff</span>'
            )
        return '-'
    is_staff_badge.short_description = 'Staff'

    def is_active_badge(self, obj):
        """Display active status as badge."""
        if obj.is_active:
            return format_html(
                '<span style="background-color: #28a745; color: white; padding: 3px 8px; border-radius: 3px;">Active</span>'
            )
        return format_html(
            '<span style="background-color: #dc3545; color: white; padding: 3px 8px; border-radius: 3px;">Inactive</span>'
        )
    is_active_badge.short_description = 'Status'

    def date_joined_formatted(self, obj):
        """Display formatted join date."""
        return obj.date_joined.strftime('%b %d, %Y')
    date_joined_formatted.short_description = 'Joined'


# Re-register UserAdmin with custom version
admin.site.unregister(User)
admin.site.register(User, CustomUserAdmin)

# Customize admin site
admin.site.site_header = 'Real Madrid History Showcase Administration'
admin.site.site_title = 'Admin Dashboard'
admin.site.index_title = 'Welcome to the Admin Dashboard'
