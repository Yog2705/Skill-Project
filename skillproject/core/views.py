from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required

from .models import Role, RoleSkill, Skill, UserSkill


# ---------------- HOME ----------------
def home(request):
    roles = Role.objects.all()
    return render(request, 'core/home.html', {'roles': roles})


# ---------------- ROLE DETAIL ----------------
def role_detail(request, role_id):
    role = get_object_or_404(Role, id=role_id)
    role_skills = RoleSkill.objects.filter(role=role).select_related('skill')

    total_importance = 0
    obtained_score = 0

    if request.user.is_authenticated:
        user_skill_qs = UserSkill.objects.filter(user=request.user)
        has_user_skills = user_skill_qs.exists()

        user_skills = {
            us.skill.id: us.proficiency
            for us in user_skill_qs
        }
    else:
        user_skills = {}
        has_user_skills = False

    for rs in role_skills:
        total_importance += rs.importance
        user_proficiency = user_skills.get(rs.skill.id, 0)
        obtained_score += (user_proficiency / 5) * rs.importance

    readiness = 0
    if total_importance > 0 and has_user_skills:
        readiness = int((obtained_score / total_importance) * 100)

    return render(request, 'core/role_detail.html', {
        'role': role,
        'role_skills': role_skills,
        'readiness': readiness,
        'has_user_skills': has_user_skills
    })


# ---------------- REGISTER ----------------
def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        User.objects.create_user(username=username, password=password)
        return redirect('login')

    return render(request, 'core/register.html')


# ---------------- LOGIN ----------------
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            return render(request, 'core/login.html', {
                'error': 'Invalid username or password'
            })

    return render(request, 'core/login.html')


# ---------------- LOGOUT ----------------
def logout_view(request):
    logout(request)
    return redirect('login')


# ---------------- MY SKILLS ----------------
@login_required
def my_skills(request):
    skills = Skill.objects.all()
    user_skills = UserSkill.objects.filter(user=request.user)

    user_skill_map = {
        us.skill.id: us.proficiency for us in user_skills
    }

    if request.method == 'POST':
        for skill in skills:
            level = request.POST.get(f'skill_{skill.id}')
            if level:
                UserSkill.objects.update_or_create(
                    user=request.user,
                    skill=skill,
                    defaults={'proficiency': int(level)}
                )
        return redirect('my_skills')

    return render(request, 'core/my_skills.html', {
        'skills': skills,
        'user_skill_map': user_skill_map
    })
