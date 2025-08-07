"""
Simplified Agno Playground for GPT-OSS Pro Mode
Based on the actual Agno documentation examples
"""
import os
from agno.agent import Agent
from agno.playground import Playground
from agno_gpt_oss_model import GPTOSSProMode

def create_simple_agent():
    """Create a simple GPT-OSS Pro Mode agent"""
    return Agent(
        name="GPT-OSS Pro",
        model=GPTOSSProMode(number_of_candidates=5),
        description="Enhanced AI using GPT-OSS Pro Mode",
        instructions="You are an AI assistant powered by GPT-OSS Pro Mode that generates multiple candidate responses and synthesizes the best answer.",
        markdown=True
    )

def main():
    # Check API key
    if not os.getenv("GROQ_API_KEY"):
        print("❌ GROQ_API_KEY not set")
        print("Set with: export GROQ_API_KEY='your_key'")
        return
    
    # Create agent
    print("🤖 Creating GPT-OSS Pro Mode agent...")
    agent = create_simple_agent()
    print(f"✅ Agent created: {agent.name}")
    
    # Create and serve playground
    print("🚀 Starting playground...")
    playground = Playground(agents=[agent])
    
    try:
        # Get the FastAPI app from the playground
        app = playground.get_app()
        playground.serve(app, port=7777)
    except Exception as e:
        print(f"❌ Error starting playground: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()