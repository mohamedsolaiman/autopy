"""
AutoPy - Weather Informer
Author: Mohamed Solaiman
Description: CLI tool that fetches current weather data from wttr.in.
Supports forecasts, metric/USCS units, and multiple languages.
Built while learning API consumption with Python.
"""


import click
import locale
import requests


# Service configuration
WEATHER_URL = 'https://wttr.in/{loc}?{fore}{metric}{col}AF&lang={lang}&format={fmt}'
ERROR_MSG = '[AutoPy] Error: could not reach weather service. Status code: {}.'
CONN_ERROR = '[AutoPy] Error: no internet connection available.'
FORECAST_DESC = 'Include forecast for today and tomorrow.'
METRIC_DESC = 'Use metric units (Celsius).'
USCS_DESC = 'Use US customary units (Fahrenheit).'
LANG_DESC = 'Language code (ISO 639-1). Default: system locale.'
COLOR_DESC = 'Keep or remove terminal color codes.'
ONELINE_DESC = 'Short one-line summary with emojis.'


def get_default_language():
    """Detect the system's default language."""
    try:
        return locale.getdefaultlocale()[0][:2]
    except Exception:
        return 'en'


@click.command(context_settings=dict(help_option_names=['-h', '--help']))
@click.argument('location', default='')
@click.option('-f', '--forecast', is_flag=True, help=FORECAST_DESC)
@click.option('-m', '--metric', 'metric', flag_value='m', help=METRIC_DESC)
@click.option('-u', '--uscs', 'metric', flag_value='u', help=USCS_DESC)
@click.option('-l', '--language', default=get_default_language(), help=LANG_DESC)
@click.option('--colors/--no-colors', default='True', help=COLOR_DESC)
@click.option('-o', '--one-line', is_flag=True, help=ONELINE_DESC)
def fetch_weather(location, forecast, metric, language, colors, one_line):
    """AutoPy Weather — fetches weather from wttr.in."""
    request_url = WEATHER_URL.format(
        loc=location,
        fore='2' if forecast else '0',
        metric=metric if metric is not None else '',
        lang=language,
        col='' if colors else 'T',
        fmt='4' if one_line else ''
    )
    try:
        resp = requests.get(request_url)
        if resp.ok:
            print(resp.text)
        else:
            print(ERROR_MSG.format(resp.status_code))
    except requests.exceptions.ConnectionError:
        print(CONN_ERROR)


if __name__ == '__main__':
    fetch_weather()
