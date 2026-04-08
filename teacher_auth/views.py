from __future__ import annotations

from django.contrib.auth import logout
from django.http import HttpRequest, JsonResponse
from django.shortcuts import redirect, render
from django.views.decorators.http import require_http_methods

from accaunt.models import UserRole
from .services import (
    AuthService,
    InactiveUser,
    InvalidCredentials,
)


def _build_user_payload(user) -> dict:
    return {
        "id": user.id,
        "role": user.role,
        "account_unique_id": user.account_unique_id,
        "first_name": user.first_name,
        "last_name": user.last_name,
        "username": user.username,
    }


@require_http_methods(["GET", "POST"])
def login_view(request: HttpRequest):
    if request.method == "GET":
        if request.user.is_authenticated:
            if request.user.role == UserRole.TEACHER:
                return redirect("accaunt:dashboard")
        return render(request, "auth/login.html")
    
    identifier = request.POST.get("identifier", "").strip()
    password = request.POST.get("password", "")

    if not identifier or not password:
        return render(
            request,
            "auth/login.html",
            {"error": "Both identifier and password are required.", "identifier": identifier},
            status=400,
        )

    auth_service = AuthService()

    try:
        if identifier.isdigit() and len(identifier) == 7:
            # Student login via account_unique_id
            user = auth_service.login_as_student(
                request, account_unique_id=identifier, password=password
            )
        else:
            # Teacher/Admin login via username
            user = auth_service.login_as_teacher(
                request, username=identifier, password=password
            )
    except InvalidCredentials:
        return render(
            request,
            "auth/login.html",
            {"error": "Invalid identifier or password.", "identifier": identifier},
            status=401,
        )
    except InactiveUser:
        return render(
            request,
            "auth/login.html",
            {"error": "This account is inactive.", "identifier": identifier},
            status=403,
        )

    if user is None:
        return render(
            request,
            "auth/login.html",
            {"error": "Invalid identifier or password.", "identifier": identifier},
            status=401,
        )
    # API clients support
    if request.headers.get("Accept", "").find("application/json") != -1:
        return JsonResponse(
            {"detail": "Login successful.", "user": _build_user_payload(user)}
        )

    # Browser form redirect
    if user.role == UserRole.TEACHER:
        return redirect("accaunt:dashboard")
    else:
        return redirect("courses:list")


@require_http_methods(["GET"])
def login_success_view(request: HttpRequest):
    if not request.user.is_authenticated:
        return redirect("auth:login")
    return render(
        request,
        "auth/login_success.html",
        {"user": request.user},
    )


@require_http_methods(["GET", "POST"])
def logout_view(request: HttpRequest):
    logout(request)
    return redirect("teacher_auth:login")