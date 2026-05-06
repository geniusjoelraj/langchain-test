from langchain.agents import create_agent

import weather_service

city = input("City: ")
agent = create_agent(
    model="openrouter:baidu/cobuddy:free",
    tools=[weather_service.get_weather],
    system_prompt="You are a helpful assistant",
)

result = agent.invoke(
    {"messages": [{"role": "user", "content": f"What's the weather in {city}?"}]}
)
print(result["messages"][-1].content_blocks[-1]["text"])
