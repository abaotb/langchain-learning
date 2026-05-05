from langchain.llms.base import LLM
from langchain.llms.utils import enforce_stop_tokens
from transformers import AutoTokenizer, AutoModel
from typing import List,Optional

class ChatGLM2(LLM):
    max_token: int = 4096
    temperature: float = 0.8
    top_p = 0.9
    tokenizer: object = None
    model :object = None
    history = []

    def __init__(self):
        super().__init__()

    @property
    def __llm_type(self) -> str:
        return "ChatGLM2"

    def load_model(self,model_path=None):
        self.tokenizer = AutoTokenizer.from_pretrained(model_path, trust_remote_code=True)
        self.model = AutoModel.from_pretrained(model_path, trust_remote_code=True).half().cuda() #.float()

    def _call(self,prompt:str,stop:Optional[List[str]] = None) -> str:
        response, _ = self.model.chat(
            self.tokenizer,
            prompt,
            history = self.history,
            max_token=self.max_token,
            temperature = self.temperature,
            top_p=self.top_p
        )
        if stop is not None:
            response = enforce_stop_tokens(response,stop)
        self.history = self.history + [[None,response]]
        return response


if __name__ == '__main__':
    model = ChatGLM2()
    model.load_model(r'D:\chatglm2-6b-int4')
    response = model('hello')
    print(response)