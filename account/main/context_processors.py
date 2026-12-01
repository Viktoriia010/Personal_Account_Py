
from .translations import TRANSLATIONS


def language_context(request):
    language = request.COOKIES.get('language', 'uk')

    if language not in TRANSLATIONS:
        language = 'uk'

    return {
        't': TRANSLATIONS[language],
        'language': language,
    }
