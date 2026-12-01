from datetime import datetime

from django.shortcuts import render, redirect


class VisitMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        visit_count = request.COOKIES.get('visit_count')
        response = self.get_response(request)

        if visit_count is None:
            visit_count = 1
        else:
            visit_count = int(visit_count) + 1


        # print(response)
        response.set_cookie('visit_count', visit_count,  max_age=30 * 24 * 60 * 60)
        response.set_cookie('last_visit', datetime.now().strftime('%d.%m.%Y %H:%M:%S'),  max_age=30 * 24 * 60 * 60)


        return response


class RulesMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        accepted_rules = request.COOKIES.get('accepted_rules')

        if accepted_rules is None and request.path != '/rules/':
            return redirect('rules')

        response = self.get_response(request)
        return response

