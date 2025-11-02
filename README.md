# Chatbot with LLM Integration

A Python chatbot application that uses Fanar LLM (or other compatible LLM APIs) to generate intelligent responses. This project provides a flexible framework for integrating various large language models into a conversational interface.

## Features

- 🤖 Interactive chatbot interface
- 🔌 Flexible LLM API integration (OpenAI-compatible)
- 💬 Conversation history management
- ⚙️ Configurable via JSON file or environment variables
- 🔒 Secure API key management
- 🎯 Customizable system prompts

## Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

### Setup

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd finanicial_inclusion
   ```

2. **Create and activate virtual environment** (if not already done)
   ```bash
   python -m venv venv
   # On Windows
   venv\Scripts\activate
   # On Linux/Mac
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure the chatbot**
   
   Copy the example configuration file:
   ```bash
   copy config.json.example config.json
   ```
   
   Edit `config.json` with your LLM API details:
   ```json
   {
       "api_url": "https://your-fanar-llm-api-url.com/v1/chat/completions",
       "api_key": "your-api-key-here",
       "model": "fanar-llm-model-name",
       "max_tokens": 1000,
       "temperature": 0.7,
       "system_prompt": "You are a helpful assistant.",
       "timeout": 30
   }
   ```

   **OR** use environment variables:
   ```bash
   export LLM_API_URL="https://your-api-url.com/v1/chat/completions"
   export LLM_API_KEY="your-api-key"
   export LLM_MODEL="model-name"
   ```

## Usage

### Command Line Interface

Run the chatbot interactively:
```bash
python chatbot.py
```

You can then type messages and the chatbot will respond. Available commands:
- Type `quit` or `exit` to end the conversation
- Type `reset` to clear conversation history

### Programmatic Usage

```python
from chatbot import Chatbot

# Initialize chatbot
chatbot = Chatbot("config.json")

# Start a conversation
response = chatbot.chat("Hello, how are you?")
print(response)

# Continue the conversation
response = chatbot.chat("Tell me about Python")
print(response)

# Reset conversation
chatbot.reset_conversation()
```

### Using with Fanar LLM

To use this chatbot with Fanar LLM specifically:

1. Update `config.json` with Fanar LLM API endpoint:
   ```json
   {
       "api_url": "https://fanar-llm-api-url.com/v1/chat/completions",
       "api_key": "your-fanar-api-key",
       "model": "fanar-model-name"
   }
   ```

2. If Fanar LLM uses a different API format, you can extend the `FanarLLMClient` class in `llm_client.py` to handle specific requirements.

## Project Structure

```
.
├── chatbot.py          # Main chatbot application
├── llm_client.py       # LLM API client implementation
├── config.py           # Configuration management
├── config.json         # Configuration file (create from example)
├── config.json.example # Example configuration
├── requirements.txt    # Python dependencies
├── README.md          # This file
└── .gitignore         # Git ignore rules
```

## Configuration Options

| Option | Description | Default |
|--------|-------------|---------|
| `api_url` | LLM API endpoint URL | Required |
| `api_key` | API authentication key | Required |
| `model` | Model name to use | `gpt-3.5-turbo` |
| `max_tokens` | Maximum tokens in response | `1000` |
| `temperature` | Response creativity (0-1) | `0.7` |
| `system_prompt` | System message for LLM | `You are a helpful assistant.` |
| `timeout` | API request timeout (seconds) | `30` |

## API Compatibility

This chatbot is designed to work with OpenAI-compatible APIs. If your LLM API (like Fanar LLM) uses a different format, you may need to:

1. Modify the `_make_api_request` method in `llm_client.py`
2. Modify the `_extract_response` method to handle your API's response format
3. Update the payload structure if needed

## Security Notes

- **Never commit `config.json`** - it contains your API key
- Use environment variables in production
- Keep your API keys secure
- The `.gitignore` file is configured to exclude `config.json`

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

This project is open source and available under the MIT License.

## Troubleshooting

### API Connection Issues
- Verify your API URL is correct
- Check that your API key is valid
- Ensure you have internet connectivity
- Check firewall settings

### Response Format Errors
- Verify your LLM API uses OpenAI-compatible format
- If not, extend `FanarLLMClient` class for custom format
- Check API documentation for response structure

### Import Errors
- Ensure virtual environment is activated
- Run `pip install -r requirements.txt`
- Check Python version (3.7+)

## Support

For issues or questions, please open an issue on GitHub.

