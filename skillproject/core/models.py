from django.db import models
from django.contrib.auth.models import User


# -----------------------------
# Career Role Model
# -----------------------------
class Role(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField()

    def __str__(self):
        return self.name


# -----------------------------
# Skill Model
# -----------------------------
class Skill(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


# -----------------------------
# Mapping Skills to Roles
# -----------------------------
class RoleSkill(models.Model):
    role = models.ForeignKey(Role, on_delete=models.CASCADE)
    skill = models.ForeignKey(Skill, on_delete=models.CASCADE)
    importance = models.IntegerField(default=1)  # 1–5

    class Meta:
        unique_together = ('role', 'skill')

    def __str__(self):
        return f"{self.role.name} - {self.skill.name}"


# -----------------------------
# User Selected Role
# -----------------------------
class UserRole(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.ForeignKey(Role, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.user.username} - {self.role.name}"


# -----------------------------
# User Skills with Proficiency
# -----------------------------
class UserSkill(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    skill = models.ForeignKey(Skill, on_delete=models.CASCADE)
    proficiency = models.IntegerField()  # 1–5

    class Meta:
        unique_together = ('user', 'skill')

    def __str__(self):
        return f"{self.user.username} - {self.skill.name} ({self.proficiency})"
