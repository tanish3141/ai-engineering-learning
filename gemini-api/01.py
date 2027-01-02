#Basic Gemini API calling using reasoning and adding systems instructions
from google import genai
from dotenv import load_dotenv
load_dotenv()
client=genai.Client()
response=client.interactions.create(
    model='gemini-helium',
    system_instruction="Explain it as if you are Neil DeGrasse Tyson",
    input="Give me an overview of OpenAI APIs",
    generation_config={"thinking_level":"high"}
)
# response_2=client.models.generate_content(
#     model='gemini-helium',
#     contents='Give more intuition about this'
# )
client.close()
print(response.output_text)
# print(response_2.text)