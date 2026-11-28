MIN_QUESTION_LENGTH = 3


def validate_question_payload(payload):
  """Validate the JSON body for POST /api/ask.

  Return:
    (question, None) when valid
    (None, error_dict) when invalid
  """
  if not isinstance(payload, dict):
    return None, {
      'error': 'invalid_request',
      'message': 'Request body must be a JSON object.'
    }
    
  if 'question' not in payload:
    return None, {
      'error': 'invalid_request',
      'message': 'Question is required.'
    }
  
  question = payload['question']
  
  if not isinstance(question, str):
    return None, {
      'error': 'invalid_request',
      'message': 'Question cannot be blank.'
    }
  
  if len(question) < MIN_QUESTION_LENGTH:
    return None, {
      'error':'invalid_request',
      'message': 'Question must be at least 3 characters.'
    }
  
  return question, None