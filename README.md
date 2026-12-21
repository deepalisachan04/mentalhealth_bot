# Mental Health Bot

**[Try the scripted conversation memory demo](https://deepali-sachan-projects.lushjaguar512.chatgpt.site/#conversation)**

A local Flask and Gemini prototype for supportive conversation and draft summaries. Use fictional examples only. This project has no clinical validation.

## Local development

From backend, install dependencies with `python -m pip install -r requirements.txt`. Set GOOGLE_API_KEY and LANGSMITH_API_KEY in a local .env file and run `python app.py`. Keep the service on localhost. Review provider tracing before use.

## API walkthrough

1. POST JSON `{"user_name":"Demo","query":"I have a presentation tomorrow."}` to /ask_mental_health_agent.
2. Keep the returned conversation_token private. Include it in the next JSON body alongside user_name and query. Ask “What am I preparing for?” to check continuity.
3. POST the conversation_token in a JSON object to /clear_conversation. Reusing the old token starts an empty conversation.

The backend retains up to three exchanges per token in memory across at most 100 conversations. Restarting clears local history. Clearing local memory does not delete provider logs. Clients that send only user_id receive independent replies. Open http://127.0.0.1:5000/demo for the included local client. It keeps the token in page memory. The separate frontend submodule is unchanged.

Run `python -m unittest test_conversation` in backend for offline storage tests. The separate /generate_health_report endpoint generates a draft from the supplied fields.
