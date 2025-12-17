from langchain_core.prompts import PromptTemplate

# Define the prompt template to reuse anywhere we need it

template = PromptTemplate(
    template="Explain the following topic in a {style} style with a {length} length:\n\n{paper}",
    input_variables=["paper", "style", "length"],
    validate_template=True
) 


template.save("explanation_prompt_template.json")