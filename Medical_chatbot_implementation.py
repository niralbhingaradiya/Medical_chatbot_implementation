from transformers import pipeline
 
# 1. Load a question-answering pipeline (general-purpose LLM)
qa = pipeline("text-generation", model="gpt2")
 
# 2. Rule-based triage logic (simplified)
def rule_based_response(user_input):
    if "fever" in user_input.lower() and "cough" in user_input.lower():
        return "It could be a respiratory infection. Monitor symptoms and consider seeing a doctor if it worsens."
    elif "headache" in user_input.lower() and "nausea" in user_input.lower():
        return "These may be signs of a migraine. Try rest and hydration, and consult a physician if persistent."
    else:
        return None
 
# 3. Chatbot interaction loop
print("Welcome to MedBot! Ask your symptom-related questions. Type 'exit' to quit.")
while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        break
    
    # First try rule-based logic
    response = rule_based_response(user_input)
    
    # If no rule match, fallback to LLM-generated response
    if response is None:
        response = qa(user_input, max_length=50, num_return_sequences=1)[0]["generated_text"]
    
    print("MedBot:", response)