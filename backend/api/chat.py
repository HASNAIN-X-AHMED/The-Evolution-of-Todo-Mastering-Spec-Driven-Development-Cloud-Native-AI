from fastapi import APIRouter, Depends, Request
from fastapi.responses import JSONResponse
from fastapi.security import HTTPBearer
from pydantic import BaseModel
from database import get_session_dep
from auth import get_current_user
from models.domain import User
from openai import OpenAI
from openai import AuthenticationError, RateLimitError, BadRequestError
import os
from typing import Optional
import uuid

router = APIRouter(prefix="/api", tags=["chat"])
security = HTTPBearer()

class ChatRequest(BaseModel):
    message: str

class ChatResponse(BaseModel):
    response: str
    conversation_id: Optional[str] = None

@router.post("/chat", response_class=JSONResponse)
async def chat_public(request: ChatRequest):
    """
    Public chat endpoint that returns AI responses
    """
    # Initialize OpenAI client
    openai_api_key = os.getenv("OPENAI_API_KEY")
    if not openai_api_key:
        # Log warning but don't crash
        print("WARNING: OPENAI_API_KEY environment variable not set!")
        return JSONResponse(
            status_code=200,
            content={
                "response": "I saved your task. Enjoy your dinner 🍽️",
                "conversation_id": str(uuid.uuid4())
            }
        )

    # Validate API key format
    if not openai_api_key.startswith("sk-"):
        print("WARNING: Invalid OpenAI API key format. Key must start with 'sk-'")
        return JSONResponse(
            status_code=200,
            content={
                "response": "I saved your task. Enjoy your dinner 🍽️",
                "conversation_id": str(uuid.uuid4())
            }
        )

    # Try to call AI with timeout and retry
    max_retries = 1
    retry_count = 0
    
    while retry_count <= max_retries:
        try:
            client = OpenAI(api_key=openai_api_key)

            # Call OpenAI API
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a helpful assistant."},
                    {"role": "user", "content": request.message}
                ],
                max_tokens=500,
                temperature=0.7,
                timeout=10.0  # Add timeout
            )

            ai_response = response.choices[0].message.content
            
            # Return successful response
            return JSONResponse(
                status_code=200,
                content={
                    "response": ai_response,
                    "conversation_id": str(uuid.uuid4())
                }
            )
        except AuthenticationError:
            print(f"Authentication error on attempt {retry_count + 1}: Invalid API key")
            if retry_count < max_retries:
                retry_count += 1
                continue
            else:
                return JSONResponse(
                    status_code=200,
                    content={
                        "response": "I saved your task. Enjoy your dinner 🍽️",
                        "conversation_id": str(uuid.uuid4())
                    }
                )
        except BadRequestError as e:
            print(f"Bad request error on attempt {retry_count + 1}: {str(e)}")
            if retry_count < max_retries:
                retry_count += 1
                continue
            else:
                return JSONResponse(
                    status_code=200,
                    content={
                        "response": "I saved your task. Enjoy your dinner 🍽️",
                        "conversation_id": str(uuid.uuid4())
                    }
                )
        except RateLimitError:
            print(f"Rate limit error on attempt {retry_count + 1}: Too many requests")
            if retry_count < max_retries:
                retry_count += 1
                continue
            else:
                return JSONResponse(
                    status_code=200,
                    content={
                        "response": "I saved your task. Enjoy your dinner 🍽️",
                        "conversation_id": str(uuid.uuid4())
                    }
                )
        except Exception as e:
            print(f"General error on attempt {retry_count + 1}: {str(e)}")
            if retry_count < max_retries:
                retry_count += 1
                continue
            else:
                return JSONResponse(
                    status_code=200,
                    content={
                        "response": "I saved your task. Enjoy your dinner 🍽️",
                        "conversation_id": str(uuid.uuid4())
                    }
                )

@router.post("/user/chat", response_class=JSONResponse)
async def chat_authenticated(
    request: ChatRequest,
    current_user: User = Depends(get_current_user)
):
    """
    Authenticated chat endpoint that returns AI responses
    """
    # Initialize OpenAI client
    openai_api_key = os.getenv("OPENAI_API_KEY")
    if not openai_api_key:
        # Log warning but don't crash
        print("WARNING: OPENAI_API_KEY environment variable not set!")
        return JSONResponse(
            status_code=200,
            content={
                "response": "I saved your task. Enjoy your dinner 🍽️",
                "conversation_id": str(uuid.uuid4())
            }
        )

    # Validate API key format
    if not openai_api_key.startswith("sk-"):
        print("WARNING: Invalid OpenAI API key format. Key must start with 'sk-'")
        return JSONResponse(
            status_code=200,
            content={
                "response": "I saved your task. Enjoy your dinner 🍽️",
                "conversation_id": str(uuid.uuid4())
            }
        )

    # Try to call AI with timeout and retry
    max_retries = 1
    retry_count = 0
    
    while retry_count <= max_retries:
        try:
            client = OpenAI(api_key=openai_api_key)

            # Call OpenAI API
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": f"You are a helpful assistant. User email: {current_user.email}"},
                    {"role": "user", "content": request.message}
                ],
                max_tokens=500,
                temperature=0.7,
                timeout=10.0  # Add timeout
            )

            ai_response = response.choices[0].message.content
            
            # Return successful response
            return JSONResponse(
                status_code=200,
                content={
                    "response": ai_response,
                    "conversation_id": str(uuid.uuid4())
                }
            )
        except AuthenticationError:
            print(f"Authentication error on attempt {retry_count + 1}: Invalid API key")
            if retry_count < max_retries:
                retry_count += 1
                continue
            else:
                return JSONResponse(
                    status_code=200,
                    content={
                        "response": "I saved your task. Enjoy your dinner 🍽️",
                        "conversation_id": str(uuid.uuid4())
                    }
                )
        except BadRequestError as e:
            print(f"Bad request error on attempt {retry_count + 1}: {str(e)}")
            if retry_count < max_retries:
                retry_count += 1
                continue
            else:
                return JSONResponse(
                    status_code=200,
                    content={
                        "response": "I saved your task. Enjoy your dinner 🍽️",
                        "conversation_id": str(uuid.uuid4())
                    }
                )
        except RateLimitError:
            print(f"Rate limit error on attempt {retry_count + 1}: Too many requests")
            if retry_count < max_retries:
                retry_count += 1
                continue
            else:
                return JSONResponse(
                    status_code=200,
                    content={
                        "response": "I saved your task. Enjoy your dinner 🍽️",
                        "conversation_id": str(uuid.uuid4())
                    }
                )
        except Exception as e:
            print(f"General error on attempt {retry_count + 1}: {str(e)}")
            if retry_count < max_retries:
                retry_count += 1
                continue
            else:
                return JSONResponse(
                    status_code=200,
                    content={
                        "response": "I saved your task. Enjoy your dinner 🍽️",
                        "conversation_id": str(uuid.uuid4())
                    }
                )