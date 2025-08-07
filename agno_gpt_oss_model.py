"""
Custom Agno Model for GPT-OSS Pro Mode
Integrates the gpt-oss-pro-mode functionality with Agno agents
"""
import os
import json
import asyncio
import logging
from datetime import datetime
from typing import Dict, Any, List, Optional, Iterator, AsyncGenerator, Union, Type

try:
    from agno.models.base import Model
    from agno.types.message import Message
    from agno.models.response import ModelResponse, ModelResponseEvent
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
        
        def response(self, messages, **kwargs):
            # Mock implementation - just call invoke
            return self.invoke(messages)
    
    class Message:
        def __init__(self, role: str, content: str):
            self.role = role
            self.content = content
    
    class ModelResponseEventValue:
        def __init__(self, value):
            self.value = value
    
    class ModelResponseEvent:
        assistant_response = ModelResponseEventValue("AssistantResponse")
    
    class ModelResponse:
        def __init__(self, content: str = "", **kwargs):
            from time import time
            self.content = content
            self.event = kwargs.get('event', ModelResponseEvent.assistant_response)
            self.tool_executions = kwargs.get('tool_executions', None)
            self.tool_calls = kwargs.get('tool_calls', [])
            self.role = kwargs.get('role', 'assistant')
            self.thinking = kwargs.get('thinking', None)
            self.redacted_thinking = kwargs.get('redacted_thinking', None)
            self.reasoning_content = kwargs.get('reasoning_content', None)
            self.citations = kwargs.get('citations', None)
            self.audio = kwargs.get('audio', None)
            self.image = kwargs.get('image', None)
            self.extra = kwargs.get('extra', None)
            self.created_at = kwargs.get('created_at', int(time()))
            for key, value in kwargs.items():
                setattr(self, key, value)

from pro_mode import pro_mode

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    datefmt='%H:%M:%S'
)
logger = logging.getLogger('GPTOSSProMode')

class GPTOSSProMode(Model):
    """Custom Agno model that uses GPT-OSS Pro Mode for enhanced responses"""
    
    def __init__(self, number_of_candidates: int = 5, groq_api_key: Optional[str] = None, **kwargs):
        super().__init__(**kwargs)
        
        # Model configuration
        self.id = "gpt-oss-pro-mode"
        self.name = "GPT-OSS Pro Mode"
        self.provider = "Groq"
        
        # Base class attributes
        self.assistant_message_role = "assistant"
        self.tool_message_role = "tool"
        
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
        prompt_preview = prompt[:100] + "..." if len(prompt) > 100 else prompt
        
        logger.info(f"🚀 Starting GPT-OSS Pro Mode generation")
        logger.info(f"📝 Prompt: {prompt_preview}")
        logger.info(f"🔄 Generating {self.number_of_candidates} candidate responses...")
        
        start_time = datetime.now()
        
        # Use pro_mode to generate enhanced response
        result = pro_mode(
            prompt=prompt, 
            n_runs=self.number_of_candidates,
            groq_api_key=self.groq_api_key
        )
        
        end_time = datetime.now()
        duration = (end_time - start_time).total_seconds()
        
        # Log detailed results
        if "candidates" in result:
            logger.info(f"✅ Generated {len(result['candidates'])} candidates in {duration:.2f}s")
            for i, candidate in enumerate(result['candidates'], 1):
                preview = candidate[:80] + "..." if len(candidate) > 80 else candidate
                logger.info(f"   Candidate {i}: {preview}")
        
        final_preview = result['final'][:100] + "..." if len(result['final']) > 100 else result['final']
        logger.info(f"🎯 Final synthesized response: {final_preview}")
        logger.info(f"⚡ Total processing time: {duration:.2f}s")
        
        return ModelResponse(
            content=result["final"],
            event=ModelResponseEvent.assistant_response.value,
            role="assistant"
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
        
        # Get the content from the ModelResponse
        content = response.content if hasattr(response, 'content') else str(response)
        
        # Simulate streaming by yielding words
        words = content.split()
        for word in words:
            yield word + " "

    def response(
        self,
        messages: List[Message],
        response_format: Optional[Union[Dict, Type]] = None,
        tools: Optional[List[Dict[str, Any]]] = None,
        functions: Optional[Dict[str, Any]] = None,
        tool_choice: Optional[Union[str, Dict[str, Any]]] = None,
        tool_call_limit: Optional[int] = None,
    ) -> ModelResponse:
        """
        Generate a response from the model.
        This method is required by Agno's base Model class.
        """
        # Use the base class implementation which will call our invoke method
        return super().response(
            messages=messages,
            response_format=response_format,
            tools=tools,
            functions=functions,
            tool_choice=tool_choice,
            tool_call_limit=tool_call_limit,
        )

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

    def get_instructions_for_model(self, instructions: Optional[List[str]] = None) -> Optional[str]:
        """
        Get instructions formatted for the model
        Required by Agno's agent system
        """
        if not instructions:
            return None
        
        if isinstance(instructions, list):
            return "\n".join(instructions)
        return str(instructions)

    def get_system_message_for_model(self, system_message: Optional[str] = None) -> Optional[str]:
        """
        Get system message formatted for the model
        Required by Agno's agent system
        """
        if not system_message:
            return None
        return str(system_message)


    async def ainvoke(self, messages: List[Message]) -> ModelResponse:
        """
        Asynchronous invoke method
        Required by Agno's Model base class
        """
        # For now, use synchronous method (could be improved with actual async implementation)
        return self.invoke(messages)

    async def ainvoke_stream(self, messages: List[Message]) -> AsyncGenerator[str, None]:
        """
        Asynchronous streaming invoke method
        Required by Agno's Model base class
        """
        # Get the full response first (pro_mode doesn't support streaming)
        response = await self.ainvoke(messages)
        content = response.content if hasattr(response, 'content') else str(response)
        
        # Simulate streaming by yielding words
        words = content.split()
        for word in words:
            await asyncio.sleep(0.01)  # Small delay to simulate streaming
            yield word + " "

    async def aresponse_stream(self, messages: List[Message], **kwargs):
        """
        Async streaming response method
        Required by Agno's Model base class for streaming
        """
        # Get the full response first
        response = await self.ainvoke(messages)
        
        # Since GPT-OSS Pro Mode doesn't naturally support streaming,
        # yield the complete response as a single chunk
        yield response

    def parse_provider_response(self, response: Any, **kwargs) -> ModelResponse:
        """
        Parse the raw response from the model provider into a ModelResponse
        Required by Agno's Model base class
        """
        if isinstance(response, ModelResponse):
            return response
        
        # If response is a string, wrap it in ModelResponse
        if isinstance(response, str):
            return ModelResponse(
                content=response,
                event=ModelResponseEvent.assistant_response.value,
                role="assistant"
            )
        
        # If response is a dict (from pro_mode), extract content
        if isinstance(response, dict):
            return ModelResponse(
                content=response.get("final", str(response)),
                event=ModelResponseEvent.assistant_response.value,
                role="assistant"
            )
        
        # Fallback: convert to string
        return ModelResponse(
            content=str(response), 
            event=ModelResponseEvent.assistant_response.value,
            role="assistant"
        )

    def parse_provider_response_delta(self, response: Any) -> ModelResponse:
        """
        Parse the streaming response from the model provider into ModelResponse objects
        Required by Agno's Model base class
        """
        # Create ModelResponse with proper event type for streaming
        return ModelResponse(
            content=str(response),
            event=ModelResponseEvent.assistant_response.value,
            role="assistant"
        )

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "GPTOSSProMode":
        """Create model from dictionary representation"""
        return cls(**data)