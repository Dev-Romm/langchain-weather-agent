import os
import certifi
import requests
import streamlit as st
from dotenv import load_dotenv

from langchain_openai import AzureChatOpenAI
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain import hub
from langchain.tools import tool

from langchain.agents import create_react_agent, AgentExecutor

# LOAD ENV VARIABLES

os.environ["SSL_CERT_FILE"] = certifi.where()
load_dotenv()

AZURE_OPENAI_API_KEY=os.getenv("AZURE_OPENAI_API_KEY")
AZURE_OPENAI_ENDPOINT=os.getenv("AZURE_OPENAI_ENDPOINT")
WEATHERSTACK_API_KEY=os.getenv("WEATHERSTACK_API_KEY")
TAVILY_API_KEY=os.getenv("TAVILY_API_KEY")

search_tool = TavilySearchResults(max_results=2)

@tool
def get_weather_data(city: str) -> str:
    """
    Fetch current weather information for a city.
    """

    url = (
        f"https://api.weatherstack.com/current?access_key={WEATHERSTACK_API_KEY}&query={city}"
    )

    response = requests.get(url)

    data = response.json()

    if "current" not in data:
        return f"Could not fetch weather data for {city}"

    return (
        f"City: {city}\n"
        f"Temperature: {data['current']['temperature']} degree celcius\n"
        f"Weather: {data['current']['weather_descriptions'][0]}\n"
        f"Humidity: {data['current']['humidity']}%"
    )

search_tool = TavilySearchResults(max_results=2)

# LLM

llm = AzureChatOpenAI(
    azure_deployment="gpt-4.1-mini",
    api_version="2024-02-15-preview",
    temperature=0,
    api_key=AZURE_OPENAI_API_KEY,
    azure_endpoint=AZURE_OPENAI_ENDPOINT
)

prompt = hub.pull("hwchase17/react")

tools = [search_tool, get_weather_data]

# Create Agent

agent = create_react_agent(
    llm=llm,
    tools=tools,
    prompt=prompt,   
)

# Agent Executor

agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True
)

# RUN

def run_agent(query: str) -> str:
    response = agent_executor.invoke({"input": query})
    return response["output"]

def main():
    st.set_page_config(page_title="Weather Agent", page_icon="☀️")
    st.title("Weather Agent")
    st.write("Ask about a city and the agent will search the web and report the current weather.")

    query = st.text_input(
        "Enter a question",
        value="Find the capital city of Kenya and then find its current weather."
    )

    if st.button("Run Agent"):
        with st.spinner("Thinking..."):
            result = run_agent(query)
        st.success("Result")
        st.write(result)


if __name__ == "__main__":
    main()