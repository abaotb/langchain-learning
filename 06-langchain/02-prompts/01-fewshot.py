from sys import prefix

from langchain_community.llms import QianfanLLMEndpoint
from langchain_core.prompts import PromptTemplate,FewShotPromptTemplate
from nltk.stem.util import suffix_replace

model = QianfanLLMEndpoint(streaming=True,model="ERNIE-Speed-8K")
example_template = """
单词: {word}
反义词: {antonym}\\n
"""

examples = [
    {"word": "开心", "antonym": "难过"},
    {"word": "高", "antonym": "矮"},
]


examples_prompt = PromptTemplate(
    input_variables=['word','antonym'],
    template=example_template
)
print(examples_prompt)

fewShotPromptTemplate =FewShotPromptTemplate(
    examples = examples,
    example_prompt= examples_prompt,
    prefix="给出每个单词的反义词",
    suffix="单词: {input}\\n反义词:",
    input_variables=['input'],
    example_separator="\\n",
)

text = fewShotPromptTemplate.format(input='长')
print(text)
print('*'*80)
model.invoke(text)
