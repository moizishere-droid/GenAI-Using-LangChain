from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from typing import TypedDict , Annotated , Optional , Literal


load_dotenv()
model = ChatOpenAI()

###################################
# SIMPLE WORKFLOW WITH TYPEDDICT
class ReviewSummary(TypedDict):
    summary: str
    sentiment: str

structured_model = model.with_structured_output(ReviewSummary)

result = structured_model.invoke("""The build quality is solid and the performance is better than expected.
                      Battery life easily lasts a full day. Definitely worth the price.""")

print(result)

####################################
# ANNOTATED WORKFLOW WITH TYPEDDICT
class ReviewSummary(TypedDict):
    key_themes: Annotated[list[str], "Write dowmn the key themes mentioned in the review"]
    summary: Annotated[str, "A brief summary of the review"]
    sentiment: Annotated[Literal["pos","neg"], "The overall sentiment of the review, e.g., positive,negative,neutral"]
    pros : Annotated[Optional[list[str]], "List the pros mentioned in the review"]
    cons : Annotated[Optional[list[str]], "List the cons mentioned in the review"]

structured_model = model.with_structured_output(ReviewSummary)

result = structured_model.invoke("""I have been using this product for a little over a month, and it is a strange mix of impressive design and frustrating execution. The build quality feels premium, and the packaging gives the impression of a high-end device. Performance-wise, it handles everyday tasks smoothly, and the interface is surprisingly intuitive.
But the longer you use it, the more you notice the cracks. The battery life drops faster than advertised, especially during heavy use, and the device tends to heat up after 30to 40 minutes of continuous testing. The software updates promised in the documentation haven not arrived yet, which makes some of the advanced features feel incomplete.
It is not a bad purchase, but it is definitely not as polished as the marketing suggests. If they fix the stability issues and deliver consistent updates, this could easily become one of the best options in its price range. For now, it sits in that uncomfortable middle—good enough to use daily, but not good enough to fully recommend without warnings.""")

print(result)