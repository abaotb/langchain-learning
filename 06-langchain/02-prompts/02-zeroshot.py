from langchain_community.llms import QianfanLLMEndpoint
from langchain_core.prompts import PromptTemplate

model = QianfanLLMEndpoint(streaming=True,model="ERNIE-Speed-8K")

template = "我的邻居姓{lastname}，他生了个儿子，给他儿子起个名字"

prompt = PromptTemplate(input_variables=['lastname'],template=template)

prompt = prompt.format(lastname='刘')
print(prompt)

print(model.invoke(prompt))