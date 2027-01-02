#multi turn conversations
from google import genai
from dotenv import load_dotenv
load_dotenv()
client=genai.Client()
interaction_1=client.interactions.create(
    model='gemini-helium',
    input='Explain Client-Server Architecture'
)
interaction_2=client.interactions.create(
    model='gemini-helium',
    input='Give more intuition of this',
    previous_interaction_id=interaction_1.id,
    stream=True
)
for event in interaction_2:
    if event.event_type=="step.delta":
        if event.delta.type=='text':
            print(event.delta.text,end="")
