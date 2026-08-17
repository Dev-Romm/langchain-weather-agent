# Weather Agent App

A simple LangChain-powered weather assistant that uses Azure OpenAI and a search tool to answer questions about a city and retrieve current weather information.

## Features

- Azure OpenAI chat model integration
- Tavily web search for locating relevant city information
- Weatherstack API integration for current weather data
- Agent-based workflow using LangChain ReAct patterns
- Streamlit web interface for interactive use

## Project Structure

- `app.py` - Streamlit app and agent setup
- `requirements.txt` - Python dependencies
- `.env` - environment variables for API keys and Azure settings
- `research/agent_demo.ipynb` - notebook prototype

## Requirements

- Python 3.10
- Azure OpenAI deployment
- Tavily API key
- Weatherstack API key

## Setup

1. Create and activate a virtual environment:

```powershell
py -3.10 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

3. Create a `.env` file in the project root with the following values:

```env
AZURE_OPENAI_API_KEY=your_azure_openai_key
AZURE_OPENAI_ENDPOINT=https://your-resource-name.openai.azure.com/
WEATHERSTACK_API_KEY=your_weatherstack_key
TAVILY_API_KEY=your_tavily_key
```

4. Start the app:

```powershell
streamlit run app.py
```

## Example Questions

- "What is the capital city of Kenya?"
- "What is the weather in Nairobi right now?"
- "Find the current weather for Tokyo and summarize it."

## Notes

- The app uses a LangChain ReAct agent that can combine weather data and web search in one workflow.
- Make sure your Azure OpenAI deployment name matches the `azure_deployment` configured in `app.py`.
- Weatherstack requires a valid API key and may have usage limits depending on your plan.

## Troubleshooting

### Module import errors

Ensure you're using the project virtual environment and that dependencies are installed:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### Azure OpenAI auth errors

Check that:

- the API key is valid
- the endpoint is correct
- the deployment name matches your Azure resource
- the API version is supported by your model

### Weather API errors

Check your Weatherstack key and confirm the city name is valid.

## License

This project is for educational and personal use.
