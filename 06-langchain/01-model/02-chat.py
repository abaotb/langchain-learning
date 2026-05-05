import os

from langchain_community.chat_models import QianfanChatEndpoint
from langchain_core.messages import HumanMessage
from langchain_core.prompts import ChatPromptTemplate

os.environ['QIANFAN_AK'] = "SPPejIX4r2mEUdjdkVNwxTHc"
os.environ['QIANFAN_SK'] = "hOGdXomPZu8FRL51dkBZrEee4tqaS6PM"

str = """您是一位专业的鲜花店文案撰写员。\n
对于售价为 {price} 元的 {flower_name} ，您能提供一个吸引人的简短描述吗？
注意: 文字不要超过50个字符"""

prompt_template = ChatPromptTemplate.from_template(str)
message = prompt_template.format_messages(flower_name='康乃馨', price='100')
print(message)

model = QianfanChatEndpoint(model='ChatGLM2-6B-32K')

# message = [HumanMessage('写个情书')]
print(model.invoke(message))