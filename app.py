print("AI Resume Line Improver")
print("------------------------")

user_input = input("Enter your resume line: ")

# AI-style improvement logic
if "chatbot" in user_input.lower():
    output = "Developed an AI-powered chatbot using Python and Natural Language Processing to enhance user interaction."
    
elif "project" in user_input.lower():
    output = "Designed and developed a real-world project using Python, focusing on problem-solving and practical implementation."
    
elif "python" in user_input.lower():
    output = "Utilized Python programming to build efficient and scalable solutions for real-world applications."
    
else:
    output = f"Developed and implemented {user_input} while improving problem-solving and programming skills."

print("\nImproved Resume Line:\n")
print(output)
