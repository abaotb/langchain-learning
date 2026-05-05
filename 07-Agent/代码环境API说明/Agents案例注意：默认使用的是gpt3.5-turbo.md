```python
OPENAI_API_KEY="sk-E4eivwgVIiSZaTuvEJErWJJy4b9PlYaYxDURfpzooeCga3zb"
OPENAI_BASE_URL="https://api.chatanywhere.tech/v1"
tan_shu_api = 'a71ad488584c30992c65d861b28fab96'
zhipu_api = "494befe940369b52ee9fc199056ffb87.I2au2urFWd76PDof"
```

### Agents案例注意：默认使用的是gpt3.5-turbo（用这个就行，其他太贵）

注意：OPENAI_API_KEY和OPENAI_BASE_URL是可以调用GPT3.5和GPT4的，我已经花钱买的够用了，应该余额还有10块，PPT介绍的有怎么买的，这个GPT只在Agent项目的时候使用了

如果想使用本地模型，可以下载ollama，然后下载对应模型后，在去Agent里面实现

### Function Call案例注意

用的是GLM4模型，需要zhipu_api，注册地址:https://open.bigmodel.cn/usercenter/apikeys

zhipu_api需要自己申请，我的应该过期了，第一次申请就可以赠送200w tokens，比较方便。

### Assistant API 案例注意

使用的是国产Minmax平台实现的，可以自己申请，我记得代码里面的还可以用：https://platform.minimaxi.com/user-center/basic-information

申请需要一个groupID和 API Key



