from typing import TypedDict

class Person(TypedDict):
    name: str
    age: int


new_person : Person = {
    "name": "Alice",
    "age": "30",
}
print(new_person)


"""
PROBLEM STAREMENT --> WE HAVE REVIEWS OF PHONES AND WE SEND THESE TO LLM SO WE GET STRUCTURED OUTPUT
                    {SUMMARY:"" , SENTIMENT:""}
"""

