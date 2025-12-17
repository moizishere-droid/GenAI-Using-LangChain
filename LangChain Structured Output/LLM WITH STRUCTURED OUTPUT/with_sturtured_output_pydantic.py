from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from pydantic import BaseModel,Field
from typing import Literal, Optional



load_dotenv()
model = ChatOpenAI()

"""
###################################
# SIMPLE WORKFLOW WITH TYPEDDICT
class ReviewSummary(BaseModel):
    summary: str
    sentiment: str

structured_model = model.with_structured_output(ReviewSummary)

result = structured_model.invoke("The build quality is solid and the performance is better than expected.Battery life easily lasts a full day. Definitely worth the price.")

print(result)
"""
####################################
# Field WORKFLOW WITH pydantic
class ReviewSummary(BaseModel):
    key_themes: list[str] = Field(description="List the key themes discussed in the review")
    summary: str = Field(description="A brief summary of the review")
    sentiment: Literal["pos","neg"] = Field(default=None , description="The overall sentiment of the review, e.g., positive,negative,neutral")
    pros : Optional[list[str]] = Field(default=None , description="List the pros mentioned in the review")
    cons : Optional[list[str]] = Field(default=None , description="List the cons mentioned in the review")
    name : Optional[str] = Field(default=None , description="Who write this review")

structured_model = model.with_structured_output(ReviewSummary)

result = structured_model.invoke("""I have been using this product for a little over a month, and it is a strange mix of impressive design and frustrating execution. The build quality feels premium, and the packaging gives the impression of a high-end device. Performance-wise, it handles everyday tasks smoothly, and the interface is surprisingly intuitive.
But the longer you use it, the more you notice the cracks. The battery life drops faster than advertised, especially during heavy use, and the device tends to heat up after 30to 40 minutes of continuous testing. The software updates promised in the documentation haven not arrived yet, which makes some of the advanced features feel incomplete.
It is not a bad purchase, but it is definitely not as polished as the marketing suggests. If they fix the stability issues and deliver consistent updates, this could easily become one of the best options in its price range. For now, it sits in that uncomfortable middle—good enough to use daily, but not good enough to fully recommend without warnings.""")

print(result)