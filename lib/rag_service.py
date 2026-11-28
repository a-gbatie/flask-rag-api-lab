from lib.model_client import ModelClientError, generate_answer
from lib.prompt_builder import build_rag_prompt
from lib.response_formatter import (
    format_fallback_response,
    format_sources,
    format_success_response,
)
from lib.retrieval import DEFAULT_TOP_K, retrieve_context


def answer_question(
  question,
  retriever=None,
  prompt_builder=None,
  model_client=None,
  top_k=DEFAULT_TOP_K,
):
  """Run the full RAG workflow for a validated question."""
  if retriever is None:
    retriever = retrieve_context

  if prompt_builder is None:
    prompt_builder = build_rag_prompt

  if model_client is None:
    model_client = generate_answer

  context_chunks = retriever(question, top_k=top_k)

  context_chunks = [
    chunk
    for chunk in (context_chunks or [])
    if isinstance(chunk, dict)
    and isinstance(chunk.get('text'), str)
    and chunk['text'].strip()
  ]

  if not context_chunks:
    return format_fallback_response(question)

  prompt = prompt_builder(question, context_chunks)

  answer = model_client(prompt)

  if not isinstance(answer, str) or not answer.strip():
    raise ModelClientError('Model returned no usable answer.')

  sources = format_sources(context_chunks)

  return format_success_response(answer, sources)