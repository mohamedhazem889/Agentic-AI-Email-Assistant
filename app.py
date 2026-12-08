from functools import lru_cache
from pathlib import Path
from uuid import UUID
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

app = FastAPI(title='Email Assistant')

@lru_cache(maxsize=1)
def get_agent():
    from email_assistant.graph import build_email_agent
    return build_email_agent()

class Email(BaseModel):
    author: str = Field(min_length=1, max_length=300)
    to: str = Field(min_length=1, max_length=300)
    subject: str = Field(min_length=1, max_length=500)
    email_thread: str = Field(min_length=1, max_length=20000)
    user_id: UUID

@app.post('/api/analyze')
def analyze(email: Email):
    try:
        result = get_agent().invoke({'email_input': email.model_dump(exclude={'user_id'}), 'messages': []}, config={'configurable': {'langgraph_user_id': str(email.user_id)}, 'recursion_limit': 30})
        actions = []
        response = ''
        for message in result.get('messages', []):
            if message.type == 'ai':
                for call in message.tool_calls:
                    actions.append({'name': call['name'], 'args': call['args']})
                if message.content and not message.tool_calls:
                    response = message.content if isinstance(message.content, str) else str(message.content)
        return {'classification': result['classification'], 'reasoning': result['reasoning'], 'response': response, 'actions': actions}
    except Exception as exc:
        import logging
        logging.exception('Agent failed')
        raise HTTPException(500, f'Agent failed ({type(exc).__name__}). Check server terminal and API configuration.') from exc

app.mount('/', StaticFiles(directory=Path(__file__).parent / 'static', html=True), name='frontend')
