from django.contrib import admin
from .models import Role, Skill, RoleSkill, UserRole, UserSkill


admin.site.register(Role)
admin.site.register(Skill)
admin.site.register(RoleSkill)
admin.site.register(UserRole)
admin.site.register(UserSkill)

