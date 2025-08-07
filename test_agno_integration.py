#!/usr/bin/env python3
"""
Test script for the GPT-OSS Pro Mode Agno integration
"""

import os
from agno_gpt_oss_model import GPTOSSProMode, Message

def test_custom_model_interface():
    """Test that our custom model implements the required interface methods"""
    
    # Set up a test API key (you should set your real key in environment)
    test_api_key = os.getenv("GROQ_API_KEY", "test-key")
    
    # Create model instance
    model = GPTOSSProMode(
        number_of_candidates=3,
        groq_api_key=test_api_key
    )
    
    # Test messages
    messages = [
        Message(role="user", content="What is the capital of France?")
    ]
    
    # Test all required methods exist
    print("✅ Testing required method implementations...")
    
    # Check required attributes
    assert hasattr(model, 'id'), "Missing 'id' attribute"
    assert hasattr(model, 'name'), "Missing 'name' attribute"
    assert hasattr(model, 'provider'), "Missing 'provider' attribute"
    
    # Check required methods
    methods_to_check = [
        'invoke',
        'ainvoke', 
        'invoke_stream',
        'ainvoke_stream',
        'parse_provider_response',
        'parse_provider_response_delta',
        'get_system_message_for_model',
        'get_instructions_for_model'
    ]
    
    for method_name in methods_to_check:
        assert hasattr(model, method_name), f"Missing required method: {method_name}"
        assert callable(getattr(model, method_name)), f"Method {method_name} is not callable"
        print(f"  ✓ {method_name}")
    
    # Test get_system_message_for_model
    system_msg = model.get_system_message_for_model("You are a helpful assistant.")
    assert system_msg == "You are a helpful assistant."
    print("  ✓ get_system_message_for_model works correctly")
    
    # Test get_instructions_for_model
    instructions = model.get_instructions_for_model(["Be helpful", "Be concise"])
    assert instructions == "Be helpful\nBe concise"
    print("  ✓ get_instructions_for_model works correctly")
    
    # Test parse_provider_response
    response_dict = {"final": "Paris is the capital of France.", "candidates": ["Paris", "Lyon"]}
    parsed = model.parse_provider_response(response_dict)
    assert parsed.content == "Paris is the capital of France."
    print("  ✓ parse_provider_response works correctly")
    
    # Test parse_provider_response_delta
    delta_response = "Paris"
    parsed_delta = model.parse_provider_response_delta(delta_response)
    assert parsed_delta.content == "Paris"
    print("  ✓ parse_provider_response_delta works correctly")
    
    print("\n🎉 All required methods are implemented and working!")
    print(f"Model ID: {model.id}")
    print(f"Model Name: {model.name}")
    print(f"Model Provider: {model.provider}")
    
    return model

def test_with_real_agno_agent():
    """Test integration with actual Agno agent (requires agno to be installed)"""
    try:
        from agno.agent import Agent
        
        # Create model
        model = test_custom_model_interface()
        
        # Create agent with custom model
        agent = Agent(
            model=model,
            instructions=["You are a helpful AI assistant.", "Always be concise and accurate."],
            markdown=True
        )
        
        print("\n✅ Successfully created Agno agent with custom GPT-OSS Pro Mode model!")
        print(f"Agent model: {agent.model.name}")
        
        # Test a simple interaction (only if GROQ_API_KEY is set)
        if os.getenv("GROQ_API_KEY"):
            print("\n🧪 Testing actual model invocation...")
            try:
                response = agent.run("What is 2+2?")
                print(f"Response: {response.content if hasattr(response, 'content') else response}")
            except Exception as e:
                print(f"Model invocation failed (expected without real API key): {e}")
        else:
            print("\n⚠️  Set GROQ_API_KEY environment variable to test actual model invocation")
            
    except ImportError:
        print("\n⚠️  Agno not installed. Install with: pip install agno")
    except Exception as e:
        print(f"\n❌ Error testing with Agno agent: {e}")

if __name__ == "__main__":
    print("Testing GPT-OSS Pro Mode Agno Integration\n")
    
    # Test interface compliance
    test_custom_model_interface()
    
    # Test with real Agno agent
    test_with_real_agno_agent()