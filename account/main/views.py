
from django.http.request import HttpRequest
from django.http.response import HttpResponse
from django.shortcuts import render, redirect

from .translations import TRANSLATIONS


def get_language(request):
    language = request.COOKIES.get('language', 'uk')

    if language not in TRANSLATIONS:
        language = 'uk'

    return language


# Спільна функція для всіх сторінок
def render_page(request, template, context=None):
    if context is None:
        context = {}

    language = get_language(request)

    context['language'] = language
    context['t'] = TRANSLATIONS[language]

    return render(request, template, context)


def dashboard(request: HttpRequest) -> HttpResponse:
    username = request.COOKIES.get('username')

    response = render_page(
        request,
        'main/dashboard.html',
        {'username': username}
    )

    if username is None and request.method == 'POST':
        username_form = request.POST.get('username_form')

        if username_form:
            response.set_cookie(
                'username',
                username_form,
                httponly=True,
                max_age=604800
            )

    return response


def settings(request: HttpRequest) -> HttpResponse:
    return render_page(
        request,
        'main/settings.html',
        {
            'username': request.COOKIES.get('username'),
            'theme': request.COOKIES.get('theme'),
        }
    )


def save_name(request: HttpRequest) -> HttpResponse:
    if request.method == 'POST':
        username_form = request.POST.get('username')
        response = redirect('settings')

        if username_form:
            response.set_cookie(
                'username',
                username_form,
                httponly=True,
                max_age=604800
            )

        return response

    return redirect('settings')


def delete_name(request: HttpRequest) -> HttpResponse:
    if request.method == 'POST':
        response = redirect('settings')
        response.delete_cookie('username')
        return response

    return redirect('settings')


def save_theme(request: HttpRequest) -> HttpResponse:
    if request.method == 'POST':
        theme = request.POST.get('theme')
        response = redirect('settings')

        if theme in ['light', 'dark']:
            response.set_cookie(
                'theme',
                theme,
                httponly=True,
                max_age=604800
            )

        return response

    return redirect('settings')


def save_language(request: HttpRequest) -> HttpResponse:
    if request.method == 'POST':
        language = request.POST.get('language')
        response = redirect('settings')

        if language in TRANSLATIONS:
            response.set_cookie(
                'language',
                language,
                httponly=True,
                max_age=604800
            )

        return response

    return redirect('settings')


# def accept_rules(request: HttpRequest) -> HttpResponse:
#     return redirect('dashboard')


def statistics(request: HttpRequest) -> HttpResponse:
    return render_page(request, 'main/statistics.html')


def history(request: HttpRequest) -> HttpResponse:
    return render_page(request, 'main/history.html')


def rules(request: HttpRequest) -> HttpResponse:
    if request.method == 'POST':
        accepted = request.POST.get('accepted')
        print(accepted)

        if accepted == 'on':
            response = redirect('dashboard')
            response.set_cookie('accepted_rules', accepted, httponly=True, max_age=604800)
            return response

        elif accepted is None:
            response = redirect('rules')
            response.delete_cookie('accepted_rules')
            return response

    return render_page(request, 'main/rules.html')

