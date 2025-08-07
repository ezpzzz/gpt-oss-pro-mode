"""
Agno Playground Example with GPT-OSS Pro Mode
This example shows how to integrate gpt-oss-pro-mode with agno-ui
"""
import os
from typing import List

try:
    from agno.agent import Agent
    from agno.playground import Playground
    from agno.storage.agent.sqlite import SqliteAgentStorage
    # Note: Using basic functionality for now, tools may need different imports
    AGNO_AVAILABLE = True
    print("✅ Agno package imported successfully")
except ImportError as e:
    print(f"Warning: agno package not installed or missing dependencies: {e}")
    print("Please install with: pip install agno")
    AGNO_AVAILABLE = False

from agno_gpt_oss_model import GPTOSSProMode

def create_gpt_oss_agents() -> List:
    """Create agents using GPT-OSS Pro Mode model"""
    
    if not AGNO_AVAILABLE:
        print("Cannot create agents without agno package installed")
        return []
    
    # Basic GPT-OSS Pro Mode Agent
    basic_agent = Agent(
        name="GPT-OSS Pro Agent",
        model=GPTOSSProMode(number_of_candidates=5),
        description="An advanced AI agent using GPT-OSS Pro Mode for enhanced responses",
        instructions=[
            "You are an advanced AI assistant powered by GPT-OSS Pro Mode",
            "Generate multiple candidate responses and synthesize the best answer",
            "Be comprehensive, accurate, and insightful in your responses",
            "Always strive for the highest quality output"
        ],
        storage=SqliteAgentStorage(table_name="gpt_oss_agent", db_file="tmp/agents.db"),
        markdown=True
    )
    
    # Research Agent (simplified for now - tools may need different setup)
    research_agent = Agent(
        name="GPT-OSS Research Agent",
        model=GPTOSSProMode(number_of_candidates=7),  # More candidates for research
        description="A research specialist using GPT-OSS Pro Mode for enhanced responses",
        instructions=[
            "You are a research specialist powered by GPT-OSS Pro Mode",
            "Generate multiple research perspectives and synthesize comprehensive answers",
            "Always provide detailed analysis and well-structured responses",
            "Structure your research reports clearly with headings and bullet points"
        ],
        storage=SqliteAgentStorage(table_name="gpt_oss_research_agent", db_file="tmp/agents.db"),
        markdown=True
    )
    
    # Code Assistant Agent (simplified for now)
    code_agent = Agent(
        name="GPT-OSS Code Assistant",
        model=GPTOSSProMode(number_of_candidates=4),
        description="A coding assistant using GPT-OSS Pro Mode for enhanced code generation",
        instructions=[
            "You are a coding assistant powered by GPT-OSS Pro Mode",
            "Generate multiple code solutions and synthesize the best approach",
            "Write clean, efficient, and well-documented code",
            "Explain your code decisions and provide alternatives when relevant",
            "Always include comments and explain your reasoning"
        ],
        storage=SqliteAgentStorage(table_name="gpt_oss_code_agent", db_file="tmp/agents.db"),
        markdown=True
    )
    
    return [basic_agent, research_agent, code_agent]

def main():
    """Main function to run the playground"""
    
    # Ensure GROQ_API_KEY is set
    if not os.getenv("GROQ_API_KEY"):
        print("Error: GROQ_API_KEY environment variable is not set")
        print("Please set it with: export GROQ_API_KEY='your_key_here'")
        return
    
    if not AGNO_AVAILABLE:
        print("Please install agno first: pip install agno")
        return
    
    # Create agents
    agents = create_gpt_oss_agents()
    
    if not agents:
        print("Failed to create agents")
        return
    
    # Create playground
    playground = Playground(agents=agents)
    
    print("Starting GPT-OSS Pro Mode Playground...")
    print("Agents available:")
    for agent in agents:
        print(f"  - {agent.name}: {agent.description}")
    
    print("\nPlayground will be available at: http://localhost:7777")
    print("Connect to: http://app.agno.com/playground")
    
    # Start the playground server
    playground.serve(port=7777, reload=True)

# For uvicorn server
app = None
if AGNO_AVAILABLE and os.getenv("GROQ_API_KEY"):
    agents = create_gpt_oss_agents()
    if agents:
        app = Playground(agents=agents)

if __name__ == "__main__":
    main()