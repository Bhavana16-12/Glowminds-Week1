

import os

from dotenv import load\_dotenv

from google import genai



load\_dotenv()



api\_key = os.getenv("GEMINI\_API\_KEY")



if not api\_key:

&#x20;   raise ValueError("API key not found!")



client = genai.Client(api\_key=api\_key)



prompts = {

&#x20;   "Basic Prompt": """

&#x20;   Explain Artificial Intelligence.

&#x20;   """,



&#x20;   "Improved Prompt": """

&#x20;   Act as a computer science teacher.

&#x20;   Explain Artificial Intelligence to a beginner.

&#x20;   Use simple English.

&#x20;   Include:

&#x20;   1. Definition

&#x20;   2. Three real-world examples

&#x20;   3. One simple analogy

&#x20;   Keep the answer under 150 words.

&#x20;   """,



&#x20;   "Few-Shot Prompt": """

&#x20;   Convert technical terms into simple explanations.



&#x20;   Examples:

&#x20;   Input: Machine Learning

&#x20;   Output: Computers learning patterns from data.



&#x20;   Input: Cloud Computing

&#x20;   Output: Using internet-based servers to store

&#x20;   data and run applications.



&#x20;   Now explain:

&#x20;   Input: Artificial Intelligence

&#x20;   Output:

&#x20;   """

}



for name, prompt in prompts.items():

&#x20;   print("\\n" + "=" \* 50)

&#x20;   print(name)

&#x20;   print("=" \* 50)



&#x20;   response = client.models.generate\_content(

&#x20;       model="gemini-3.5-flash-lite",

&#x20;       contents=prompt

&#x20;   )



&#x20;   print(response.text)



