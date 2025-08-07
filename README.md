# 🚀 GPT-OSS Pro Mode × Agno Integration

A powerful integration that brings **GPT-OSS Pro Mode's** multi-candidate generation and intelligent synthesis capabilities to the **Agno agent framework**.

[![Twitter Follow](https://img.shields.io/twitter/follow/mattshumer_?style=social)](https://x.com/mattshumer_)
[![Open Notebook In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/drive/1XeYmOHJwACtavCjJM-eOqlPxHgTD2KNP?usp=sharing)

## ✨ Features

- 🎯 **Enhanced AI Responses** - Generate 3-7 candidate responses and synthesize the best answer
- 🤖 **Custom Agno Model** - Fully integrated with Agno's agent ecosystem
- 🔄 **Multi-Agent Support** - Pre-configured agents for different use cases
- 📊 **Response Analytics** - Track candidate generation and synthesis metrics
- 🛠️ **Easy Integration** - Drop-in replacement for standard models

## 🚀 Quick Start

### Prerequisites
- Python 3.9+
- Groq API Key ([Get one free](https://console.groq.com/keys))

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/gpt-oss-pro-mode.git
cd gpt-oss-pro-mode
```

2. **Set up environment**
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

3. **Set API key**
```bash
export GROQ_API_KEY="your_groq_api_key_here"
```

4. **Run the demo**
```bash
python demo_gpt_oss_agent.py
```

## 🎯 Core Components

### `GPTOSSProMode` Custom Model
```python
from agno_gpt_oss_model import GPTOSSProMode

model = GPTOSSProMode(
    number_of_candidates=5,  # Generate 5 candidate responses
    groq_api_key="your_key"  # Optional, uses env var if not set
)
```

### Available Agents
- **GPT-OSS Pro Agent** - General-purpose enhanced responses (5 candidates)
- **GPT-OSS Research Agent** - Research specialist with comprehensive analysis (7 candidates) 
- **GPT-OSS Code Assistant** - Code generation with multiple solution approaches (4 candidates)

## 📖 Usage Examples

### Basic Usage
```python
from agno_gpt_oss_model import GPTOSSProMode, MockMessage

# Create model
model = GPTOSSProMode(number_of_candidates=3)

# Generate response
messages = [MockMessage("user", "Explain quantum computing")]
response = model.invoke_simple(messages)
print(response)
```

### With Agno Agents
```python
from agno.agent import Agent
from agno_gpt_oss_model import GPTOSSProMode

agent = Agent(
    name="Enhanced AI Assistant",
    model=GPTOSSProMode(number_of_candidates=5),
    instructions="You are an AI powered by multi-candidate generation",
    markdown=True
)
```

### Advanced Usage with Metadata
```python
result = model.response(messages)
print(f"Final Response: {result['content']}")
print(f"Generated {len(result['candidates'])} candidates")
print(f"Model: {result['metadata']['model']}")
```

## 🔧 Configuration

### Model Parameters
- `number_of_candidates` (int): Number of responses to generate (1-16, default: 5)
- `groq_api_key` (str): Groq API key (optional, uses GROQ_API_KEY env var)

### Environment Variables
- `GROQ_API_KEY`: Your Groq API key (required)

## 📁 Project Structure

```
gpt-oss-pro-mode/
├── agno_gpt_oss_model.py      # Custom Agno model implementation
├── pro_mode.py                # Core GPT-OSS Pro Mode functionality
├── demo_gpt_oss_agent.py      # Standalone demo and tests
├── agno_playground_example.py # Full Agno playground setup
├── simple_playground.py       # Simplified playground
├── requirements.txt           # Python dependencies
├── AGNO_INTEGRATION_README.md # Detailed integration guide
├── SETUP_COMPLETE.md          # Setup status and instructions
└── README.md                  # This file
```

## 🎭 How It Works

GPT-OSS Pro Mode enhances AI responses through a two-stage process:

1. **Candidate Generation** (T=0.9)
   - Generates multiple diverse responses to your prompt
   - Each candidate explores different angles and approaches
   - Higher temperature ensures creative variation

2. **Intelligent Synthesis** (T=0.2)  
   - Analyzes all candidates for strengths and weaknesses
   - Combines the best parts while removing errors and repetition
   - Lower temperature ensures coherent, focused output

### Benefits
- **Higher Quality**: Multiple perspectives → single best answer
- **Error Correction**: Cross-validation catches mistakes
- **Comprehensive Coverage**: Different angles ensure completeness
- **Consistency**: Synthesis process maintains coherent output

## 🔬 Testing

Run the comprehensive demo to see GPT-OSS Pro Mode in action:

```bash
python demo_gpt_oss_agent.py
```

Expected output:
- ✅ Multi-candidate generation demonstrations
- 📊 Response metadata and statistics
- 💬 Multi-turn conversation examples
- 🔍 Structured response with synthesis details

## 🛠️ Development

### Installing Agno (Optional)
```bash
pip install agno fastapi uvicorn sqlalchemy packaging
```

### Running Tests
```bash
# Test core functionality
python demo_gpt_oss_agent.py

# Test agent creation
python -c "from agno_playground_example import create_gpt_oss_agents; print('Agents:', len(create_gpt_oss_agents()))"
```

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)  
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [GPT-OSS Original Implementation](https://github.com/mshumer/gpt-oss-pro-mode) by Matt Shumer
- [Agno Framework](https://docs.agno.com) for the agent infrastructure
- [Groq](https://groq.com) for fast inference API

## 📞 Support

- 📖 **Documentation**: See `AGNO_INTEGRATION_README.md` for detailed setup
- 🐛 **Issues**: Report bugs in the GitHub issues
- 💬 **Questions**: Start a discussion in GitHub Discussions

---

**Ready to experience enhanced AI? Start with `python demo_gpt_oss_agent.py`!** 🎉
