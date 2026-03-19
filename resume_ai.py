user_input = input("Enter your resume line: ")

print("\nProfessional version:")

if "python" in user_input.lower():
    print("I have hands-on experience in Python with practical project development.")

elif "machine learning" in user_input.lower() or "ml" in user_input.lower():
    print("I have hands-on experience in Machine Learning with real-world project implementation.")

else:
    print("I have practical technical skills with hands-on project experience.")
    