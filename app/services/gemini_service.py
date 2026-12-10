import os
import requests
from flask import current_app
from google import genai
from google.genai.errors import APIError

class GeminiError(Exception): pass
class GeminiConfigError(GeminiError): pass
class GeminiRateLimitError(GeminiError): pass
class GeminiNetworkError(GeminiError): pass
class GeminiResponseError(GeminiError): pass

def get_api_key():
    api_key = current_app.config.get('GEMINI_API_KEY')
    if not api_key or api_key == 'your-gemini-api-key-here' or api_key.strip() == '':
        raise GeminiConfigError("Gemini API key is not configured. Please set GEMINI_API_KEY in your .env file.")
    return api_key.strip()

def generate_text(prompt: str, model: str = None) -> str:
    if not prompt or not prompt.strip():
        raise GeminiResponseError("Prompt cannot be empty.")
    api_key = get_api_key()
    if api_key.startswith('sk-'):
        custom_base = current_app.config.get('OPENAI_BASE_URL') or os.environ.get('OPENAI_BASE_URL') or os.environ.get('OMNIROUTE_BASE_URL')
        if custom_base:
            base_url = custom_base.rstrip('/')
            if not base_url.endswith('/chat/completions'):
                base_url += '/chat/completions'
            if model is None:
                model = current_app.config.get('GEMINI_MODEL', 'google/gemini-2.5-flash')
        elif api_key.startswith('sk-proj-'):
            base_url = 'https://api.openai.com/v1/chat/completions'
            if model is None:
                model = 'gpt-4o-mini'
        else:
            base_url = 'https://openrouter.ai/api/v1/chat/completions'
            if model is None:
                model = current_app.config.get('GEMINI_MODEL', 'google/gemini-2.5-flash')
                if model == 'gemini-3.8-flash': model = 'google/gemini-2.5-flash'
        headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
        payload = {"model": model, "messages": [{"role": "user", "content": prompt}]}
        try:
            resp = requests.post(base_url, json=payload, headers=headers, timeout=45)
            if resp.status_code in (401, 403): raise GeminiConfigError("Invalid Gemini API key or unauthorized access.")
            if resp.status_code == 429: raise GeminiRateLimitError("Gemini API rate limit or quota exceeded. Please try again later.")
            if resp.status_code != 200: raise GeminiError(f"Gemini API error occurred: {resp.text}")
            data = resp.json()
            if "choices" not in data or not data["choices"]: raise GeminiResponseError("Received an empty or unexpected response from Gemini API.")
            return data["choices"][0]["message"]["content"].strip()
        except GeminiError: raise
        except Exception as e: raise GeminiNetworkError("Network failure or connection timeout while communicating with Gemini API.")
    else:
        if model is None: model = current_app.config.get('GEMINI_MODEL', 'gemini-3.8-flash')
        try:
            client = genai.Client(api_key=api_key)
            res = client.models.generate_content(model=model, contents=prompt)
            if not res or not hasattr(res, 'text') or not res.text: raise GeminiResponseError("Received an empty or unexpected response from Gemini API.")
            return res.text.strip()
        except GeminiError: raise
        except (APIError, Exception) as e:
            err = str(e).lower()
            if 'quota' in err or '429' in err: raise GeminiRateLimitError("Gemini API rate limit or quota exceeded. Please try again later.")
            if 'api key' in err or 'authentication' in err or '401' in err or '403' in err: raise GeminiConfigError("Invalid Gemini API key or unauthorized access.")
            if 'timeout' in err or 'connection' in err or 'network' in err: raise GeminiNetworkError("Network failure or connection timeout while communicating with Gemini API.")
            raise GeminiError(f"Gemini API error occurred: {str(e)}")

def generate_summary(text: str, detail_level: str = 'medium') -> str:
    if not text or not text.strip(): raise GeminiResponseError("Study material text cannot be empty.")
    prompt = f"Summarise this study material ({detail_level}):\n\n{text}"
    return generate_text(prompt)

def generate_tutor_response(history_messages: list, new_message: str, model: str = None) -> str:
    if not new_message or not new_message.strip(): raise GeminiResponseError("Message cannot be empty.")
    api_key = get_api_key()
    sys_inst = "You are Study AI Academic Tutor, a patient, knowledgeable, and encouraging academic assistant for college students."
    if api_key.startswith('sk-'):
        custom_base = current_app.config.get('OPENAI_BASE_URL') or os.environ.get('OPENAI_BASE_URL') or os.environ.get('OMNIROUTE_BASE_URL')
        if custom_base:
            base_url = custom_base.rstrip('/')
            if not base_url.endswith('/chat/completions'):
                base_url += '/chat/completions'
            if model is None:
                model = current_app.config.get('GEMINI_MODEL', 'google/gemini-2.5-flash')
        elif api_key.startswith('sk-proj-'):
            base_url = 'https://api.openai.com/v1/chat/completions'
            if model is None:
                model = 'gpt-4o-mini'
        else:
            base_url = 'https://openrouter.ai/api/v1/chat/completions'
            if model is None:
                model = current_app.config.get('GEMINI_MODEL', 'google/gemini-2.5-flash')
                if model == 'gemini-3.8-flash': model = 'google/gemini-2.5-flash'
        def _get_attr(item, attr):
            if isinstance(item, dict):
                return item.get(attr)
            return getattr(item, attr, None)

        msgs = [{"role": "system", "content": sys_inst}]
        for m in history_messages:
            m_role = _get_attr(m, 'role')
            role = 'assistant' if m_role == 'assistant' else 'user'
            m_content = _get_attr(m, 'content') or ''
            msgs.append({"role": role, "content": m_content})
        msgs.append({"role": "user", "content": new_message})
        headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
        payload = {"model": model, "messages": msgs}
        try:
            resp = requests.post(base_url, json=payload, headers=headers, timeout=45)
            if resp.status_code in (401, 403): raise GeminiConfigError("Invalid Gemini API key or unauthorized access.")
            if resp.status_code == 429: raise GeminiRateLimitError("Gemini API rate limit or quota exceeded. Please try again later.")
            if resp.status_code != 200: raise GeminiError(f"Gemini API error occurred: {resp.text}")
            data = resp.json()
            if "choices" not in data or not data["choices"]: raise GeminiResponseError("Received an empty or unexpected response from Gemini API.")
            return data["choices"][0]["message"]["content"].strip()
        except GeminiError: raise
        except Exception as e: raise GeminiNetworkError("Network failure or connection timeout while communicating with Gemini API.")
    else:
        if model is None: model = current_app.config.get('GEMINI_MODEL', 'gemini-3.8-flash')
        try:
            client = genai.Client(api_key=api_key)
            history = []
            for m in history_messages:
                m_role = _get_attr(m, 'role')
                role = 'model' if m_role == 'assistant' else 'user'
                m_content = _get_attr(m, 'content') or ''
                history.append({'role': role, 'parts': [{'text': m_content}]})
            chat = client.chats.create(model=model, config={'system_instruction': sys_inst}, history=history)
            res = chat.send_message(new_message)
            if not res or not hasattr(res, 'text') or not res.text: raise GeminiResponseError("Received an empty or unexpected response from Gemini API.")
            return res.text.strip()
        except GeminiError: raise
        except (APIError, Exception) as e:
            err = str(e).lower()
            if 'quota' in err or '429' in err: raise GeminiRateLimitError("Gemini API rate limit or quota exceeded. Please try again later.")
            if 'api key' in err or 'authentication' in err or '401' in err or '403' in err: raise GeminiConfigError("Invalid Gemini API key or unauthorized access.")
            if 'timeout' in err or 'connection' in err or 'network' in err: raise GeminiNetworkError("Network failure or connection timeout while communicating with Gemini API.")
            raise GeminiError(f"Gemini API error occurred: {str(e)}")
