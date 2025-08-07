"""
Simplified Agno Playground for GPT-OSS Pro Mode
Based on the actual Agno documentation examples
"""
import os
import logging
from datetime import datetime
from agno.agent import Agent
from agno.playground import Playground
from agno_gpt_oss_model import GPTOSSProMode

# Configure playground logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    datefmt='%H:%M:%S'
)
logger = logging.getLogger('GPTOSSPlayground')

def create_simple_agent():
    """Create a simple GPT-OSS Pro Mode agent"""
    logger.info("🔧 Initializing GPT-OSS Pro Mode model...")
    model = GPTOSSProMode(number_of_candidates=5)
    logger.info(f"⚙️  Model config: {model.number_of_candidates} candidates, provider: {model.provider}")
    
    agent = Agent(
        name="GPT-OSS Pro",
        model=model,
        description="Enhanced AI using GPT-OSS Pro Mode",
        instructions="You are an AI assistant powered by GPT-OSS Pro Mode that generates multiple candidate responses and synthesizes the best answer.",
        markdown=True
    )
    logger.info(f"🤖 Agent created: {agent.name}")
    return agent

def main():
    start_time = datetime.now()
    logger.info("🚀 Starting GPT-OSS Pro Mode Playground")
    
    # Check API key
    if not os.getenv("GROQ_API_KEY"):
        logger.error("❌ GROQ_API_KEY not set")
        logger.info("💡 Set with: export GROQ_API_KEY='your_key'")
        return
    
    logger.info("✅ Groq API key found")
    
    # Create agent
    agent = create_simple_agent()
    
    # Create and serve playground
    logger.info("🌐 Setting up Agno playground server...")
    playground = Playground(agents=[agent])
    
    try:
        logger.info("🎯 Playground features:")
        logger.info("   • Multi-candidate response generation")
        logger.info("   • Intelligent synthesis")
        logger.info("   • Real-time streaming")
        logger.info("   • Enhanced error correction")
        
        logger.info("🔗 Server starting on http://localhost:7777")
        logger.info("🌍 Connect via: https://app.agno.com/playground?endpoint=localhost%3A7777/v1")
        
        # Get the FastAPI app from the playground
        app = playground.get_app()
        playground.serve(app, port=7777)
        
    except Exception as e:
        logger.error(f"💥 Playground startup failed: {e}")
        import traceback
        traceback.print_exc()
    finally:
        end_time = datetime.now()
        duration = (end_time - start_time).total_seconds()
        logger.info(f"⏱️  Total session duration: {duration:.2f}s")

if __name__ == "__main__":
    main()