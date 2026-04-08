from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.forms import PasswordChangeForm
from .models import UserRole
from .forms import TeacherProfileForm
from tests_app.models import Test,Result_store
from django.db.models import Count, Subquery, OuterRef

# Create your views here.


def teacher_required(view_func):
    def wrapper(request, *args, **kwargs):
        if request.user.role != UserRole.TEACHER:
            return redirect("teacher_auth:login")
        return view_func(request, *args, **kwargs)
    return wrapper


@login_required
@teacher_required
def dashboard(request):
    return render(request, "teacher/dashboard.html")


@login_required
@teacher_required
def profile_view(request):
    user = request.user
    if request.method == 'POST':
        if 'update_profile' in request.POST:
            profile_form = TeacherProfileForm(request.POST, request.FILES, instance=user)
            if profile_form.is_valid():
                profile_form.save()
                messages.success(request, 'Profil muvaffaqiyatli yangilandi.')
                return redirect('accaunt:profile')
            password_form = PasswordChangeForm(user)
        elif 'update_password' in request.POST:
            password_form = PasswordChangeForm(user, request.POST)
            if password_form.is_valid():
                user = password_form.save()
                update_session_auth_hash(request, user)
                messages.success(request, 'Parol muvaffaqiyatli o\'zgartirildi.')
                return redirect('accaunt:profile')
            profile_form = TeacherProfileForm(instance=user)
        else:
            profile_form = TeacherProfileForm(instance=user)
            password_form = PasswordChangeForm(user)
    else:
        profile_form = TeacherProfileForm(instance=user)
        password_form = PasswordChangeForm(user)

    test_count = Test.objects.filter(teacher=user).count()

    context = {
        'profile_form': profile_form,
        'password_form': password_form,
        'test_count': test_count,
    }
    return render(request, "teacher/profile.html", context)


@login_required
@teacher_required
def tests_view(request):

    start_time_subquery = Result_store.objects.filter(
        test=OuterRef('pk'),
    ).values('start_time')[:1]
    
    tests = Test.objects.filter(
        teacher=request.user
    ).annotate(
        question_count=Count('questions'),
        start_time=Subquery(start_time_subquery))
    for test in tests:
        total_seconds = (
            test.duration_minutes *
            test.question_count
        )

        test.umumiy_vaqt = total_seconds // 60
    context = {"tests": tests}

    return render(request,'teacher/tests.html',context)