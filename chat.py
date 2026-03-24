from openai import OpenAI
from pydantic import BaseModel, Field

class Code(BaseModel):
    diagnosis: str = Field( description="The problem with the code.")
    severity: int = Field( description="The level of severity of the problem (1-10).")
    fixed_code: str = Field(description="The fixed code for the problem.")

def generate_code(code):
    client = OpenAI()
    response = client.chat.completions.parse(
        model="gpt-4.1-mini",
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "text", 
                        "text": "Analyze this code and return details in JSON format."
                    },
                    {
                        "type": "text", 
                        "text": code 
                    },
                ],
            }
        ],
        response_format=Code,
    )
    return response.choices[0].message.parsed

result = generate_code('for(i =0; i++) print(i);')
print(f"Diagnosis: {result.diagnosis}")
print(f"Severity: {result.severity}")
print(f"Fixed Code: {result.fixed_code}")


# Diagnosis: The for loop is missing the condition
#  part, causing it to become an infinite loop
#  or not execute as intended. The middle 
# expression in the for loop header should be 
# a condition that when false stops the loop. 
# Also, 'print' is not a standard function in
#  many C-like languages; typically 'printf' or 
# a similar output function should be used. 
# Assuming a C-style language, the loop should 
# have a condition, e.g., i < some_limit, and a
# proper printing function.
# Severity: 7
# Fixed Code: for (int i = 0; i < 10; i++) {        
#     printf("%d\n", i);
# }