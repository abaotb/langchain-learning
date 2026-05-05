from langchain.chains.conversation.base import ConversationChain
from langchain_community.chat_models import QianfanChatEndpoint

conversation = ConversationChain(QianfanChatEndpoint(model='ERMINE-Speed-8K'))

result1 = conversation.predict(input="小明有1只猫")
print(result1)
print('*'*80)
result2 = conversation.predict(input="小刚有2只狗")
print(result2)
print('*'*80)
result3 = conversation.predict(input="小明和小刚一共有几只宠物?")
print(result3)
print('*'*80)