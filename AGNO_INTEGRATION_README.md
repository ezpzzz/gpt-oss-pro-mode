# GPT-OSS Pro Mode × Agno Integration

This integration brings the power of GPT-OSS Pro Mode to Agno-UI, enabling enhanced AI agent responses through multi-candidate generation and synthesis.

## 🚀 Quick Start

### Prerequisites
- Python 3.9+
- Groq API Key (free at [console.groq.com](https://console.groq.com/keys))

### 1. Basic Setup
```bash
# Already done in our setup
source .venv/bin/activate
export GROQ_API_KEY="your_groq_api_key_here"
```

### 2. Install Agno (for full playground experience)
```bash
pip install agno
```

### 3. Test the Integration
```bash
# Test standalone model
python demo_gpt_oss_agent.py

# Run full agno playground (requires agno installation)
python agno_playground_example.py
```

### 4. Connect to Agno UI
1. Visit [app.agno.com/playground](http://app.agno.com/playground)
2. Connect to your local server at `http://localhost:7777`
3. Start chatting with your GPT-OSS Pro Mode agents!

## 📁 Integration Files

### Core Files
- **`agno_gpt_oss_model.py`** - Custom Agno model class for GPT-OSS Pro Mode
- **`agno_playground_example.py`** - Playground setup with multiple agent types
- **`demo_gpt_oss_agent.py`** - Standalone demo (no agno required)
- **`pro_mode.py`** - Original GPT-OSS Pro Mode implementation

## 🤖 Available Agents

### 1. GPT-OSS Pro Agent
- **Purpose**: General-purpose enhanced responses
- **Candidates**: 5 responses synthesized into one
- **Features**: Comprehensive, accurate, insightful answers

### 2. GPT-OSS Research Agent  
- **Purpose**: Research with web search capabilities
- **Candidates**: 7 responses for thorough research
- **Tools**: DuckDuckGo search integration
- **Features**: Citations, detailed analysis, structured reports

### 3. GPT-OSS Code Assistant
- **Purpose**: Enhanced code generation and assistance  
- **Candidates**: 4 responses for optimal code solutions
- **Tools**: Python execution and testing
- **Features**: Clean code, documentation, testing

## ⚙️ Configuration

### Model Parameters
```python
model = GPTOSSProMode(
    number_of_candidates=5,  # Number of candidate responses (1-16)
    groq_api_key="your_key"  # Optional, uses env var if not set
)
```

### Agent Customization
```python
agent = Agent(
    name="Custom GPT-OSS Agent",
    model=GPTOSSProMode(number_of_candidates=3),
    instructions=[
        "Your custom instructions here",
        "Define specific behavior and expertise"
    ],
    tools=[YourCustomTools()],  # Optional tools
    storage=SqliteStorage(table_name="custom_agent"),
    markdown=True
)
```

## 🔧 Advanced Usage

### Streaming Responses
```python
for chunk in model.invoke_stream(messages):
    print(chunk, end="")
```

### Structured Responses with Metadata
```python
result = model.response(messages)
print(f"Final: {result['content']}")
print(f"Candidates: {len(result['candidates'])}")
print(f"Metadata: {result['metadata']}")
```

### Multi-turn Conversations
```python
messages = [
    Message("system", "You are a helpful assistant"),
    Message("user", "What is AI?"),
    Message("assistant", "AI is..."),
    Message("user", "Tell me more")
]
response = model.invoke(messages)
```

## 🎯 Pro Mode Benefits

### Enhanced Quality
- **Multi-candidate Generation**: Generates 3-7 responses at high temperature (0.9)
- **Intelligent Synthesis**: Combines strengths, removes errors, eliminates repetition  
- **Coherent Output**: Single best response at low temperature (0.2)

### Automatic Improvement
- **Error Correction**: Multiple perspectives catch and fix mistakes
- **Comprehensive Coverage**: Different angles ensure complete answers
- **Quality Consistency**: Synthesis process maintains high standards

### Research & Analysis
- **Multiple Perspectives**: Each candidate explores different aspects
- **Source Verification**: Cross-validation across responses
- **Depth & Breadth**: Comprehensive coverage of topics

## 🐛 Troubleshooting

### Common Issues
1. **Missing API Key**
   ```bash
   export GROQ_API_KEY="your_key_here"
   ```

2. **Agno Not Installed**
   ```bash
   pip install agno
   ```

3. **Port Already in Use**
   ```python
   # Change port in agno_playground_example.py
   playground.serve("agno_playground_example:app", port=7778)
   ```

### Error Messages
- `"GROQ_API_KEY must be set"` - Set your API key
- `"agno package not found"` - Install agno package  
- `"Connection refused"` - Check if playground server is running

## 🔮 Next Steps

### Enhancements
1. **Custom Tools Integration** - Add domain-specific tools
2. **Memory Persistence** - Implement long-term memory storage
3. **Multi-model Comparison** - Compare responses across different models
4. **Performance Optimization** - Cache frequent responses

### Advanced Features
1. **Reasoning Traces** - Show candidate generation process
2. **Quality Scoring** - Rate and rank candidate responses  
3. **Custom Synthesis** - Implement domain-specific synthesis logic
4. **Parallel Processing** - Optimize multi-candidate generation

## 📚 Resources

- [Agno Documentation](https://docs.agno.com)
- [GPT-OSS Original Notebook](https://github.com/mshumer/gpt-oss-pro-mode)
- [Groq API Documentation](https://console.groq.com/docs)

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

---

**Ready to experience enhanced AI interactions? Start with `python demo_gpt_oss_agent.py` and then move to the full playground!** 🚀