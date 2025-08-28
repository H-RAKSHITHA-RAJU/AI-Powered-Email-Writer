# generator/views.py (FINAL WORKING VERSION - COHERE)

from django.shortcuts import render
import requests
import json


def generate_email_with_cohere(points, tone, api_key):
    """Calls the Cohere API to generate an email."""

    url = "https://api.cohere.ai/v1/chat"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    preamble = f"""
    You are a professional assistant. Your task is to write a clear and concise email with a "{tone}" tone.
    Sign off the email appropriately. Do not include a subject line.
    """
    message = f"Write an email based on these bullet points: {points}"

    payload = {
        "model": "command",
        "preamble": preamble,
        "message": message,
    }

    try:
        response = requests.post(url, headers=headers, data=json.dumps(payload))
        response.raise_for_status()
        result = response.json()
        return result['text']

    except requests.exceptions.RequestException as e:
        return f"An error occurred: {e}"
    except (KeyError, IndexError) as e:
        return f"Could not parse the API response: {e}\nResponse: {response.text}"


def email_writer_view(request):
    generated_email = ""
    # Make sure your real Cohere API Key is here.
    API_KEY = "f0HJwOAfjy0EGZgqULaN9QmdBD7ccU5D3CtEFe2E"

    if request.method == 'POST':
        bullet_points = request.POST.get('bullet_points', '')
        tone = request.POST.get('tone', 'professional')

        if bullet_points and tone and API_KEY != "YOUR_COHERE_API_KEY":
            generated_email = generate_email_with_cohere(bullet_points, tone, API_KEY)
        elif API_KEY == "YOUR_COHERE_API_KEY":
            generated_email = "ERROR: Please add your Cohere API Key to the views.py file."

    context = {
        'generated_email': generated_email,
    }
    return render(request, 'generator/index.html', context)