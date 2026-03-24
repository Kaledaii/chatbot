import requests
import json

def get_ai_response(user_input, mode="serious"):
    personalities = {
        "default": "You are Luna, witty and empathetic. Keep replies short (1-3 sentences).",
        "humor": "You are Luna, playful comedian. Reply with jokes or witty one-liners.",
        "serious": "You are Luna, professional assistant. Be concise and solution-focused.",
        "flirt": "You are Luna, charming and flirty. Keep replies short and affectionate."
    }
    system_prompt = personalities.get(mode, personalities["default"])

    payload = {
        "model": "llama3.2",   # lightweight model
        "prompt": f"{system_prompt}\nUser: {user_input}\nAssistant:"
    }

    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json=payload,
            stream=True,
            timeout=30
        )

        if response.status_code != 200:
            return f"Luna hit an error (HTTP {response.status_code})."

        full_reply = ""
        print("Streaming response from Ollama:")
        for line in response.iter_lines(decode_unicode=True):
            if line:  # Ignore empty lines
                try:
                    json_data = json.loads(line)
                    # Ollama streams chunks with "response"
                    if "response" in json_data:
                        chunk=json_data["response"]
                        full_reply += chunk
                        print(chunk, end="",flush=True)
                except json.JSONDecodeError:
                    print(f"Failed to parse line: {line}")    
        print()  # Ensure the final output ends with a newline    
        return full_reply.strip()

    except requests.exceptions.ConnectionError:
        return "Luna couldn’t connect to Ollama. Is it running?"
    except requests.exceptions.Timeout:
        return "Luna took too long to reply. Try again."
    except Exception as e:
        return f"Unexpected error: {e}"