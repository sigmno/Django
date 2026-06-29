from django.contrib import admin
from django.contrib.auth.models import User
from django.contrib.auth.admin import UserAdmin as DefaultUserAdmin
from .models import Document, DataSet, WordTemplate


class DataSetInline(admin.StackedInline):
    model = DataSet
    can_delete = False
    extra = 0
    verbose_name = 'Данные пользователя для документов'
    verbose_name_plural = 'Данные пользователя для документов'
    fields = (
        'familia', 'name', 'otchestvo', 'fio_genitive',
        'tip', 'tip_title', 'module', 'module_code', 'specialization', 'specialty_name',
        'kurs', 'group', 'date_begin', 'date_finish',
        'head1', 'head2', 'ruc_pract', 'year',
        'practice_place', 'practice_address', 'practice_time',
        'assignment_module_name', 'assignment_part1', 'assignment_part2', 'assignment_part3', 'assignment_part4',
        'assignment_hours', 'assignment_report_date', 'assignment_accept_date',
    )


admin.site.unregister(User)


@admin.register(User)
class UserAdmin(DefaultUserAdmin):
    list_display = ('username', 'email', 'first_name', 'last_name', 'is_staff', 'is_active', 'date_joined')
    list_filter = ('is_staff', 'is_superuser', 'is_active', 'date_joined')
    search_fields = ('username', 'email', 'first_name', 'last_name', 'practice_data__familia', 'practice_data__name')
    inlines = (DataSetInline,)


@admin.register(WordTemplate)
class WordTemplateAdmin(admin.ModelAdmin):
    list_display = ('template_type', 'file', 'uploaded_at', 'comment')
    list_filter = ('template_type',)
    search_fields = ('file', 'comment')
    readonly_fields = ('uploaded_at',)


@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = ['id', 'name']
    search_fields = ['name']
    list_editable = ['name']


@admin.register(DataSet)
class DataSetAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'familia', 'name', 'otchestvo', 'group', 'kurs']
    search_fields = ['user__username', 'familia', 'name', 'otchestvo', 'group']
    list_filter = ['kurs', 'group']
