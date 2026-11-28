import requests

DEFAULT_MODEL_NAME = "llama3.2"
DEFAULT_BASE_URL = "http://localhost:11434"


class ModelClientError(Exception):
  """Raised when the local model service cannot return a usable answer."""


def generate_answer(prompt, model_name=DEFAULT_MODEL_NAME, base_url=DEFAULT_BASE_URL):
  """Send the prompt to a local Ollama model and return the generated answer."""
  
  if not isinstance(prompt, str) or not prompt.strip():
    raise ModelClientError("Prompt cannot be blank.")

  url = f"{base_url.rstrip('/')}/api/generate"

  payload = {
    "model": model_name,
    "prompt": prompt.strip(),
    "stream": False
  }

  try:
    response = requests.post(
      url,
      json=payload,
      timeout=60
    )

    response.raise_for_status()

  except requests.RequestException as error:
    raise ModelClientError(
      f"Model request failed: {error}"
    ) from error

  try:
    data = response.json()

  except ValueError as error:
    raise ModelClientError(
      "Model returned invalid JSON."
    ) from error

  if not isinstance(data, dict):
    raise ModelClientError("Model returned an invalid response.")

  answer = data.get("response")

  if not isinstance(answer, str) or not answer.strip():
    raise ModelClientError("Model returned no usable answer.")

  return answer.strip()