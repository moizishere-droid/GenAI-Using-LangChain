from langchain_huggingface import ChatHuggingFace , HuggingFacePipeline

llm = HuggingFacePipeline.from_model_id(
    model_id="TheBloke/TinyLlama-1.1B-Chat-v1.0-GGUF",
    task="text-generation",
    pipeline_kwargs={"temperature":0.5,"max_new_tokens": 50},
)

model = ChatHuggingFace(llm=llm)

response = model.invoke("What is the capital of Pakistan?")

print(response.content)