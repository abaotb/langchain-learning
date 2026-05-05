from langchain_community.llms import QianfanLLMEndpoint
from langchain_core.prompts import PromptTemplate
from langchain.chains import LLMChain, SimpleSequentialChain

model = QianfanLLMEndpoint(streaming=True,model="ERNIE-Speed-8K")
template = "我的邻居姓{lastname}，他生了个儿子，给他儿子起个名字"

prompt = PromptTemplate(input_variables=['lastname'],
               template=template)

# prompt = prompt.format(lastname='刘')

chain1 = LLMChain(llm=model, prompt=prompt).invoke("王")


prompt2 = PromptTemplate(input_variables=['child_name'],
               template='邻居的儿子名字叫{child_name}，给他起一个小名')

chain2 = LLMChain(llm=model,prompt=prompt2)

chain = SimpleSequentialChain(chain=[chain1,chain2])
print(chain.invoke('刘'))
