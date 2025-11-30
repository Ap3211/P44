import os 
from google import genai
from google.genai import types
import config

client = genai.Client(api_key=config.GEMINI_API_KEY)

def generate_response(prompt,temperature = 0.3):
    try:
        contents = [types.Content(role="user", parts=[types.Part.from_text(text=prompt)])]
        config_params = types.GenerateContentConfig(temperature=temperature)
        response = client.models.generate_content(model="gemini-2.0-flash", contents=contents, config=config_params)
        return response.text
    except Exception as e:
        return f"Error: {str(e)}"

def reinforcement_learning_activity():
    print("\n==== REINFORCEMENT LEARNING ACTIVITY ====\n")
    prompt = input("Enter a prompt for the AI model (eg.,'Describe the lion'):")
    initial_response = generate_response(prompt)
    print(f"\nInitial AI Response: {initial_response}")
    rating = int(input("Rate the response from 1 (bad) to 5 (good): "))
    feedback = input("Provide feedback for improvement: ")
    improved_response = f"{initial_response} (Improved with your feedback: {feedback})"
    print(f"\nImproved AI Response: {improved_response}")
    print("\nReflection: ")
    print("1. How did the model's response improve with feedback ?")
    print("2. How did the rating influence the AI's adjustment?")

def role_based_prompt_activity():
    print("\n==== ROLE BASED PROMPT ACTIVITY ====\n")
    category = input("Enter a category (eg. science, history, math):")
    item = input(f"Enter a specific {category} topic (eg. 'photosynthesis' for science):")
    teacher_prompt = f"You are a teacher. Explain {item} in simple terms."
    expert_prompt = f"You are an expert in {category}. Explain {item} in a detailed, technical manner."
    student_prompt = f"You are speaking to a peer student. Explain {item} in a relatable way for a high school or college student."
    business_prompt = f"You are a business leader. Explain the practical applications and strategic value of {item}."

    teacher_response = generate_response(teacher_prompt)
    expert_response = generate_response(expert_prompt)
    student_response = generate_response(student_prompt)
    business_response = generate_response(business_prompt)

    print(f"\n--- Teacher's Perspective ---\n{teacher_response}") 
    print(f"\n--- Expert's Perspective ---\n{expert_response}")
    print(f"\n--- Peer Student's Perspective ---\n{student_response}")
    print(f"\n--- Business Leader's Perspective ---\n{business_response}")

    print("\nTask 4: Compare the responses.")
    print("Which response felt most appropriate for its role? How did tone and complexity differ?")

    print("\nTask 5: Reflect.")
    print("How can role-based prompts influence the tone and complexity of AI-generated content?")
    print("How can this be used in real-world scenarios?")

def run_activity():
    print("\n==== AI Learning Activity ====\n")
    activity_choice = input("Which activity would ypu like to run? (1: Reinforcement Learning, 2:Role-Based Prompts):")
    if activity_choice == "1":
        reinforcement_learning_activity()
    elif activity_choice == "2":
        role_based_prompt_activity()
    else:
        print("Invalid choice. Please chose either 1 or 2.")

if __name__ == "__main__":
    run_activity()
