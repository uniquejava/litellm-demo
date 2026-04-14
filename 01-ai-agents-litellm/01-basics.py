"""
01-basics.py - Basic LiteLLM Usage

这个是 litellm sdk 的基础用法, 不需要启动 gateway/server

This demonstrates the fundamentals of using LiteLLM to call different AI models
with a unified interface. LiteLLM supports 100+ LLM providers including:
- OpenAI
- Anthropic
- Google (gemini-pro, gemini-flash, etc.)
- And many more!

Key concept: Same code works across all providers - just change the model name!
"""
from litellm import completion
from dotenv import load_dotenv

# Load environment variables (API keys)
load_dotenv()

def basic_completion(model: str, prompt: str) -> str | None:
    """Make a basic completion call to any LLM via LiteLLM"""
    response = completion(
        model=model,
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt},
        ],
    )
    return response.choices[0].message.content

print(basic_completion('ollama/qwen2.5:3b', "Hello"))