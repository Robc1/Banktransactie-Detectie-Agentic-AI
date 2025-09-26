#agent_logic.py
import ollama 
model_name = 'gemma3:4b'


def LLM_classification(transactionId, reasons):
    print("ollama model")
   
    system_message = {
        "role": "system", 
        "content": "You are a compliance officer classifying transactions."
    }

    user_message = {
        "role": "user", 
        "content": f"Transaction: {transactionId}\nReasons: {reasons}\nClassify this transaction as LEGIT or SUSPICIOUS and explain why."
    }
    messages = [system_message, user_message]

    response = ollama.chat(
    model=model_name, 
    messages=messages,
    )

    content = response['message']['content']

    return {"id": transactionId, 
            "classification": "UNKNOWN", 
            "explanation": content}

  
