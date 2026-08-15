def optimize_prompt(basic_prompt):
    improved_prompt = f"""
Role:
Act as an expert assistant who provides accurate and helpful information
about the requested topic.

Context:
The user wants a clear and useful response for the following request:
{basic_prompt}

Constraints:
- Use simple and easy-to-understand language.
- Provide accurate and relevant information.
- Avoid unnecessary or unrelated details.
- Organize the response clearly.
- Include examples when helpful.

Output Format:
Provide the response using suitable headings, bullet points,
and examples where appropriate.
"""

    return improved_prompt


print("===================================")
print("       AI PROMPT OPTIMIZER")
print("===================================")

basic_prompt = input("\nEnter your basic prompt: ")

improved_prompt = optimize_prompt(basic_prompt)

print("\n-----------------------------------")
print("ORIGINAL PROMPT")
print("-----------------------------------")
print(basic_prompt)

print("\n-----------------------------------")
print("IMPROVED PROMPT")
print("-----------------------------------")
print(improved_prompt)

print("-----------------------------------")
print("Prompt optimization completed!")