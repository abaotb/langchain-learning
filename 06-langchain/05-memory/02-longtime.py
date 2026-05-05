from langchain.memory import ChatMessageHistory
from langchain.schema import messages_from_dict,messages_to_dict

history = ChatMessageHistory()
history.add_user_message('Hello World!')
history.add_ai_message('Hellow')
print(history)

dicts = messages_to_dict(history.messages)

print(dicts)

messages = messages_to_dict(dicts)

print(messages)
