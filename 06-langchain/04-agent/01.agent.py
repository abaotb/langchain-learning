from langchain.agents import load_tools,AgentType,initialize_agent
from langchain_community.chat_models import QianfanChatEndpoint
from langchain.agents import get_all_tool_names
results = get_all_tool_names()
print(results)
model = QianfanChatEndpoint(model='ERMINE-Speed-8K')

tools = load_tools('bing-search','llm-math',llm=model)

agent = initialize_agent(tools=tools,llm=model,agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION)
print(agent.invoke('中国有多少人'))