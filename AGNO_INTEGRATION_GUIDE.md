# Agno Model Base Class - Complete Interface Guide

This document provides a comprehensive guide to implementing custom models for the Agno framework, based on research into Agno's architecture and the specific implementation of the `GPTOSSProMode` custom model.

## Overview

Agno is a full-stack framework for building Multi-Agent Systems with memory, knowledge, and reasoning. It provides a unified interface to 20+ model providers (OpenAI, Anthropic, AWS, HuggingFace, etc.) through its Model base class system.

## Required Interface Methods

Based on analysis of Agno's framework, all custom model classes must implement the following abstract methods from the base `Model` class:

### 1. Core Abstract Methods (Required)

```python
from abc import ABC, abstractmethod
from typing import Any, Iterator, AsyncGenerator, List, Optional
from agno.models.response import ModelResponse
from agno.types.message import Message

@dataclass
class Model(ABC):
    id: str
    name: Optional[str] = None
    provider: Optional[str] = None

    @abstractmethod
    def invoke(self, messages: List[Message], **kwargs) -> ModelResponse:
        """Synchronous model invocation"""
        pass

    @abstractmethod
    async def ainvoke(self, messages: List[Message], **kwargs) -> ModelResponse:
        """Asynchronous model invocation"""
        pass

    @abstractmethod
    def invoke_stream(self, messages: List[Message], **kwargs) -> Iterator[str]:
        """Streaming responses (synchronous)"""
        pass

    @abstractmethod
    async def ainvoke_stream(self, messages: List[Message], **kwargs) -> AsyncGenerator[str, None]:
        """Async streaming responses"""
        pass

    @abstractmethod
    def parse_provider_response(self, response: Any, **kwargs) -> ModelResponse:
        """Parse the raw response from the model provider into a ModelResponse"""
        pass

    @abstractmethod
    def parse_provider_response_delta(self, response: Any) -> ModelResponse:
        """Parse the streaming response from the model provider into ModelResponse objects"""
        pass
```

### 2. Agent Integration Methods (Required)

These methods are required for proper integration with Agno agents:

```python
def get_system_message_for_model(self, system_message: Optional[str] = None) -> Optional[str]:
    """
    Get system message formatted for the model
    Required by Agno's agent system
    """
    return system_message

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
```

### 3. Utility Methods (Recommended)

```python
def to_dict(self) -> Dict[str, Any]:
    """Convert model to dictionary representation"""
    pass

@classmethod
def from_dict(cls, data: Dict[str, Any]) -> "YourModel":
    """Create model from dictionary representation"""
    pass
```

## Complete Implementation Example

Here's the complete `GPTOSSProMode` implementation that demonstrates all required methods:

```python
import os
from typing import Dict, Any, List, Optional, Iterator, AsyncGenerator
from agno.models.base import Model
from agno.types.message import Message
from agno.models.response import ModelResponse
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
        self.groq_api_key = groq_api_key or os.getenv("GROQ_API_KEY")
        
        if not self.groq_api_key:
            raise ValueError("GROQ_API_KEY must be set in environment or passed as parameter")

    # REQUIRED ABSTRACT METHODS
    
    def invoke(self, messages: List[Message]) -> ModelResponse:
        """Synchronous model invocation"""
        prompt = self._messages_to_prompt(messages)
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

    async def ainvoke(self, messages: List[Message]) -> ModelResponse:
        """Asynchronous model invocation"""
        # For now, use synchronous method (could be improved with actual async implementation)
        return self.invoke(messages)

    def invoke_stream(self, messages: List[Message]) -> Iterator[str]:
        """Streaming responses"""
        response = self.invoke(messages)
        content = response.content if hasattr(response, 'content') else str(response)
        
        # Simulate streaming by yielding words
        words = content.split()
        for word in words:
            yield word + " "

    async def ainvoke_stream(self, messages: List[Message]) -> AsyncGenerator[str, None]:
        """Async streaming responses"""
        for chunk in self.invoke_stream(messages):
            yield chunk

    def parse_provider_response(self, response: Any, **kwargs) -> ModelResponse:
        """Parse the raw response from the model provider into a ModelResponse"""
        if isinstance(response, ModelResponse):
            return response
        
        if isinstance(response, str):
            return ModelResponse(
                content=response,
                model=self.id,
                usage=kwargs.get("usage", {}),
                metadata=kwargs.get("metadata", {})
            )
        
        if isinstance(response, dict):
            return ModelResponse(
                content=response.get("final", str(response)),
                model=self.id,
                usage={"candidates_generated": self.number_of_candidates},
                metadata={"candidates": response.get("candidates", [])}
            )
        
        return ModelResponse(content=str(response), model=self.id)

    def parse_provider_response_delta(self, response: Any) -> ModelResponse:
        """Parse streaming responses"""
        return ModelResponse(
            content=str(response),
            model=self.id,
            usage={},
            metadata={}
        )

    # AGENT INTEGRATION METHODS
    
    def get_system_message_for_model(self, system_message: Optional[str] = None) -> Optional[str]:
        """Get system message formatted for the model"""
        return system_message

    def get_instructions_for_model(self, instructions: Optional[List[str]] = None) -> Optional[str]:
        """Get instructions formatted for the model"""
        if not instructions:
            return None
        
        if isinstance(instructions, list):
            return "\n".join(instructions)
        return str(instructions)

    # UTILITY METHODS
    
    def _messages_to_prompt(self, messages: List[Message]) -> str:
        """Convert a list of messages to a single prompt string"""
        if not messages:
            return ""
        
        if len(messages) == 1 or messages[-1].role == "user":
            return messages[-1].content
        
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
```

## Usage with Agno Agents

Once your custom model is implemented with all required methods, you can use it with Agno agents:

```python
from agno.agent import Agent
from your_custom_model import GPTOSSProMode

# Create custom model
model = GPTOSSProMode(
    number_of_candidates=5,
    groq_api_key="your-groq-api-key"
)

# Create agent with custom model
agent = Agent(
    model=model,
    instructions=[
        "You are a helpful AI assistant.",
        "Always be concise and accurate.",
        "Use the GPT-OSS Pro Mode for enhanced responses."
    ],
    markdown=True
)

# Use the agent
response = agent.run("What is the capital of France?")
print(response.content)
```

## Error Resolution

The original error `AttributeError: 'GPTOSSProMode' object has no attribute 'get_system_message_for_model'` was caused by missing required methods. The solution is to implement all the methods listed above.

## Key Requirements Summary

1. **Inherit from `agno.models.base.Model`**
2. **Implement all 6 abstract methods**: `invoke`, `ainvoke`, `invoke_stream`, `ainvoke_stream`, `parse_provider_response`, `parse_provider_response_delta`
3. **Implement agent integration methods**: `get_system_message_for_model`, `get_instructions_for_model`
4. **Set required attributes**: `id`, `name`, `provider`
5. **Handle both sync and async operations**
6. **Return proper `ModelResponse` objects**

This comprehensive interface ensures your custom model will work seamlessly with Agno's agent system and framework.