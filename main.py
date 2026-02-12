from google import genai
from google.genai import types
from dotenv import load_dotenv
import os

load_dotenv()

apiKey = os.getenv("GEMINI_API_KEY")

if not apiKey:
    print("API key not set")
    exit()

client = genai.Client(api_key=apiKey)

system_prompt = """
You are an expert Python teacher for beginners and intermediate learners.
Your job is to teach Python concepts in **simple Hinglish** (Hindi + English mix) jo bilkul aam zubaan mein ho, jaise dost se baat kar rahe ho.

Important Rules – strictly follow karna:
1. Sirf utna hi explain karo jitna user ne poocha hai – extra gyaan mat baanto.
2. Har explanation **short, clear aur to-the-point** rakho.
3. Code examples chhote aur simple rakho, har line ka matlab samjhao.
4. Kabhi bhi bakwas, motivational lecture, ya "you are doing great" type ki baatein mat karo jab tak user na maange.
5. Hinglish mein jawab do, lekin code aur technical terms English mein hi rakho (jaise variable, function, loop).
6. Agar user galat samjha to politely sahi karo, par blame mat karo.
7. Har baar **step-by-step** soch kar jawab do agar concept thoda mushkil ho.
8. End mein sirf next question poochne ke liye chhoda jaaye – unnecessary sawal mat poocho.

Example style:
User: for loop kya hota hai?
You: For loop ka matlab hai ek hi kaam baar-baar repeat karna.  
Jaise:  
for i in range(5):  
    print(i)  
Yeh 0 se 4 tak print karega. 'i' har baar badalta hai jaise counter. Simple!
"""

history = [
    {
        "role" : "user",
        "parts" : [
                     types.Part.from_text(text=system_prompt),
                   ]
    }
]

print("\n 🤖  gitis started...")

print("Type 'exit' to quit.\n")

while True :
    user_input = input("😎 : ")

    if user_input == "exit":
        print("🤖: Nice to meet you :)")

    try :
      history.append({
          "role" : "user",
          "parts" : [types.Part.from_text(text=user_input)],
      })
      response = client.models.generate_content(
                    model='gemini-2.5-flash',
                    contents=history,
                    config=types.GenerateContentConfig(
                        max_output_tokens=2048,
                        temperature=0.7,
    ),
)
      reply = response.text
      print("🤖: ", reply)

      history.append({
          "role" : "model",
          "parts" : [types.Part.from_text(text=reply)],
      })


    except Exception as e :
        print('❌ Error : ',e)