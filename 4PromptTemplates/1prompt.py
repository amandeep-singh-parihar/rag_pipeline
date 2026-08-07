# from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate

load_dotenv()

# model = ChatOpenAI(model="gpt-5.6")
model = ChatGoogleGenerativeAI(model="gemini-3.6-flash")

# static prompt
# user_input = "summarize the attention all you need paper in 5 lines"

paper_input = "attention all you need"
style_input = "must be easy"
length_input = "5 lines"

# template
template = PromptTemplate(
    template="""
    Please summarize the research paper titled "{paper_input}" with the following
    specifications:
    Explanation Style: {style_input}
    Explanation Length: {length_input}
    1. Mathematical Details:
    - Include relevant mathematical equations if present in the paper.
    - Explain the mathematical concepts using simple, intuitive code snippets
    where applicable.
    2. Analogies:
    - Use relatable analogies to simplify complex ideas.
    If certain information is not available in the paper, respond with: "Insufficient
    information available" instead of guessing.
    Ensure the summary is clear, accurate, and aligned with the provided style and
    length.""",
    input_variables=["paper_input", "style_input", "length_input"],
    validate_template=True,
)

# dynamic prompt
prompt = template.invoke(
    {
        "paper_input": paper_input,
        "style_input": style_input,
        "length_input": length_input,
    }
)
results = model.invoke(prompt)
print(results.text)
