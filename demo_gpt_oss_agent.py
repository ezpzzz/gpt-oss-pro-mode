"""
Standalone Demo of GPT-OSS Pro Mode Integration
This script demonstrates the GPT-OSS Pro Mode model without requiring agno installation
"""
import os
from agno_gpt_oss_model import GPTOSSProMode

class MockMessage:
    """Mock message class for testing"""
    def __init__(self, role: str, content: str):
        self.role = role
        self.content = content

def demo_basic_usage():
    """Demo basic GPT-OSS Pro Mode usage"""
    print("🚀 GPT-OSS Pro Mode Demo")
    print("=" * 50)
    
    # Initialize the model
    model = GPTOSSProMode(number_of_candidates=3)
    
    # Test prompts
    test_prompts = [
        "Explain quantum computing in simple terms",
        "Write a Python function to calculate fibonacci numbers",
        "What are the key principles of good software architecture?"
    ]
    
    for i, prompt in enumerate(test_prompts, 1):
        print(f"\n📝 Test {i}: {prompt}")
        print("-" * 40)
        
        # Create mock message
        messages = [MockMessage("user", prompt)]
        
        # Get response
        try:
            response = model.invoke_simple(messages)
            print(f"✅ Response:\n{response[:500]}{'...' if len(response) > 500 else ''}")
        except Exception as e:
            print(f"❌ Error: {e}")

def demo_structured_response():
    """Demo structured response with metadata"""
    print("\n🔍 Structured Response Demo")
    print("=" * 50)
    
    model = GPTOSSProMode(number_of_candidates=2)
    messages = [MockMessage("user", "Explain the benefits of using AI agents")]
    
    try:
        result = model.response(messages)
        print(f"📄 Final Response:\n{result['content'][:300]}...")
        print(f"\n📊 Metadata:")
        print(f"  - Model: {result['metadata']['model']}")
        print(f"  - Provider: {result['metadata']['provider']}")
        print(f"  - Candidates: {result['metadata']['number_of_candidates']}")
        print(f"  - Estimated Tokens: {result['metadata']['total_tokens']}")
        print(f"\n🔄 Number of candidate responses generated: {len(result['candidates'])}")
    except Exception as e:
        print(f"❌ Error: {e}")

def demo_conversation():
    """Demo multi-turn conversation"""
    print("\n💬 Conversation Demo")
    print("=" * 50)
    
    model = GPTOSSProMode(number_of_candidates=3)
    
    # Multi-turn conversation
    messages = [
        MockMessage("system", "You are a helpful AI assistant"),
        MockMessage("user", "What is machine learning?"),
        MockMessage("assistant", "Machine learning is a subset of AI that enables computers to learn from data."),
        MockMessage("user", "Can you give me a practical example?")
    ]
    
    try:
        response = model.invoke_simple(messages)
        print(f"💭 Conversation Response:\n{response}")
    except Exception as e:
        print(f"❌ Error: {e}")

def main():
    """Run all demos"""
    # Check if API key is available
    if not os.getenv("GROQ_API_KEY"):
        print("⚠️  GROQ_API_KEY environment variable not set")
        print("Please set it with: export GROQ_API_KEY='your_key_here'")
        return
    
    print("🎯 Starting GPT-OSS Pro Mode Integration Demo\n")
    
    try:
        demo_basic_usage()
        demo_structured_response()
        demo_conversation()
        
        print("\n🎉 Demo completed successfully!")
        print("\n📋 Next Steps:")
        print("1. Install agno: pip install agno")
        print("2. Run the playground: python agno_playground_example.py")
        print("3. Connect to: http://app.agno.com/playground")
        
    except Exception as e:
        print(f"\n💥 Demo failed with error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()