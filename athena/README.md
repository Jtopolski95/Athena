# Athena
for help

## Local brain

Athena can answer from the offline library (Prepper Library, Maps, Kiwix) using the shared local
Qwen model. The gateway lives in the Diana repo under `local-brain/`; Athena connects with its own
key (`%USERPROFILE%\LocalAI\keys\athena.key`).

- `POST /api/ask {"question": "..."}` returns the answer with numbered sources and saves it to memory.
- Emitting a `library_question` event (`{"question": "..."}`) does the same in the background via `LibraryAgent`.
- Settings: `ATHENA_BRAIN_URL` (default `http://127.0.0.1:8800`), `ATHENA_BRAIN_KEY` (optional).

Note: settings now use `pydantic-settings`, since Pydantic 2 moved `BaseSettings` there and Athena
would not start without it. `asyncio` was removed from requirements.txt (it is built into Python;
the PyPI package of that name is an old backport that breaks installs).
