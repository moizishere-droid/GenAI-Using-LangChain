from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from pydantic import BaseModel,Field
from typing import Literal, Optional



load_dotenv()
model = ChatOpenAI()

# SCHEMA

json_schema = {
  "title": "Review",
  "type": "object",
  "properties": {
    "key_themes": {
      "type": "array",
      "items": {
        "type": "string"
      },
      "description": "Write down all the key themes discussed in the review in a list"
    },
    "summary": {
      "type": "string",
      "description": "A brief summary of the review"
    },
    "sentiment": {
      "type": "string",
      "enum": ["pos", "neg"],
      "description": "Return sentiment of the review either negative, positive or neutral"
    },
    "pros": {
      "type": ["array", "null"],
      "items": {
        "type": "string"
      },
      "description": "Write down all the pros inside a list"
    },
    "cons": {
      "type": ["array", "null"],
      "items": {
        "type": "string"
      },
      "description": "Write down all the cons inside a list"
    },
    "name": {
      "type": ["string", "null"],
      "description": "Write the name of the reviewer"
    }
  },
  "required": ["key_themes", "summary", "sentiment"]
}

structured_model = model.with_structured_output(json_schema)

result = structured_model.invoke("""I have been using this product for a little over a month, and it is a strange mix of impressive design and frustrating execution. The build quality feels premium, and the packaging gives the impression of a high-end device. Performance-wise, it handles everyday tasks smoothly, and the interface is surprisingly intuitive.
But the longer you use it, the more you notice the cracks. The battery life drops faster than advertised, especially during heavy use, and the device tends to heat up after 30to 40 minutes of continuous testing. The software updates promised in the documentation haven not arrived yet, which makes some of the advanced features feel incomplete.
It is not a bad purchase, but it is definitely not as polished as the marketing suggests. If they fix the stability issues and deliver consistent updates, this could easily become one of the best options in its price range. For now, it sits in that uncomfortable middle—good enough to use daily, but not good enough to fully recommend without warnings.""")

print(result)