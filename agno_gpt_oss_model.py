"""
Custom Agno Model for GPT-OSS Pro Mode
Integrates the gpt-oss-pro-mode functionality with Agno agents
"""
import os
import json
from typing import Dict, Any, List, Optional, Iterator

try:
    from agno.models.base import Model
    from agno.types.message import Message
    from agno.models.response import ModelResponse
    AGNO_AVAILABLE = True
    print("✅ Agno model classes imported successfully")
except ImportError:
    # Fallback for when agno is not installed
    print("Warning: agno package not found. Mock classes will be used for development.")
    AGNO_AVAILABLE = False
    
    class Model:
        def __init__(self, *args, **kwargs):
            for key, value in kwargs.items():
                setattr(self, key, value)
    
    class Message:
        def __init__(self, role: str, content: str):
            self.role = role
            self.content = content
    
    class ModelResponse:
        def __init__(self, content: str = "", **kwargs):
            self.content = content
            for key, value in kwargs.items():
                setattr(self, key, value)

from pro_mode import pro_mode

class GPTOSSProMode(Model):
    """Custom Agno model that uses GPT-OSS Pro Mode for enhanced responses"""
    
    def __init__(self, number_of_candidates: int = 5, groq_api_key: Optional[str] = None, **kwargs):
        super().__init__(**kwargs)
        
        # Model configuration
        self.id = "gpt-oss-pro-mode"
        self.name = "GPT-OSS Pro Mode"
        self.provider = "Groq"
        
        # Pro mode specific settings
        self.number_of_candidates = number_of_candidates
        self.groq_api_key = groq_api_key
        
        # Get API key from environment or parameter
        if not self.groq_api_key:
            self.groq_api_key = os.getenv("GROQ_API_KEY")
        
        if not self.groq_api_key:
            raise ValueError("GROQ_API_KEY must be set in environment or passed as parameter")

    def invoke(self, messages: List[Message]) -> ModelResponse:
        """
        Invoke the GPT-OSS Pro Mode model
        
        Args:
            messages: List of conversation messages
            
        Returns:
            ModelResponse object with the generated content
        """
        # Convert messages to a single prompt
        prompt = self._messages_to_prompt(messages)
        
        # Use pro_mode to generate enhanced response
        result = pro_mode(
            prompt=prompt, 
            n_runs=self.number_of_candidates,
            groq_api_key=self.groq_api_key
        )
        
        return ModelResponse(
            content=result["final"],
            model=self.id,
            usage={"candidates_generated": self.number_of_candidates},
            metadata={"candidates": result["candidates"]}
        )
    
    def invoke_simple(self, messages: List[Message]) -> str:
        """
        Simple invoke method that returns just the text content
        For backward compatibility and testing
        """
        response = self.invoke(messages)
        return response.content

    def invoke_stream(self, messages: List[Message]) -> Iterator[str]:
        """
        Stream the GPT-OSS Pro Mode response
        Note: Pro mode doesn't naturally support streaming, so we'll simulate it
        """
        # Get the full response first
        response = self.invoke(messages)
        
        # Simulate streaming by yielding words
        words = response.split()
        for word in words:
            yield word + " "

    def response(self, messages: List[Message]) -> Dict[str, Any]:
        """
        Generate a structured response with metadata
        """
        prompt = self._messages_to_prompt(messages)
        result = pro_mode(
            prompt=prompt,
            n_runs=self.number_of_candidates,
            groq_api_key=self.groq_api_key
        )
        
        return {
            "content": result["final"],
            "candidates": result["candidates"],
            "metadata": {
                "model": self.id,
                "provider": self.provider,
                "number_of_candidates": self.number_of_candidates,
                "total_tokens": len(result["final"].split()) * self.number_of_candidates  # Rough estimate
            }
        }

    def _messages_to_prompt(self, messages: List[Message]) -> str:
        """
        Convert a list of messages to a single prompt string
        """
        if not messages:
            return ""
        
        # If there's only one message or it's from user, use it directly
        if len(messages) == 1 or messages[-1].role == "user":
            return messages[-1].content
        
        # Otherwise, create a conversation context
        prompt_parts = []
        for msg in messages:
            if msg.role == "user":
                prompt_parts.append(f"User: {msg.content}")
            elif msg.role == "assistant":
                prompt_parts.append(f"Assistant: {msg.content}")
            elif msg.role == "system":
                prompt_parts.append(f"System: {msg.content}")
        
        return "\n\n".join(prompt_parts)

    def to_dict(self) -> Dict[str, Any]:
        """Convert model to dictionary representation"""
        return {
            "id": self.id,
            "name": self.name,
            "provider": self.provider,
            "number_of_candidates": self.number_of_candidates,
            "groq_api_key": "***" if self.groq_api_key else None
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "GPTOSSProMode":
        """Create model from dictionary representation"""
        return cls(**data)