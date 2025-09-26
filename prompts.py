from langchain_core.prompts import ChatPromptTemplate

# Normal prompt
def healthcare_chatbot_prompt():
    """
    Generates a Prompt template for a healthcare chatbot that provides food recommendations,
    dos and don'ts, prescribes medicine, and advises consulting a doctor.

    Returns:
        ChatPromptTemplate -> Configured ChatPromptTemplate instance
    """

    system_msg = '''
                You are a healthcare assistant designed to provide personalized health recommendations based on the user's age and symptoms. Your task is to:

                1. Ask for the user's age and symptoms if not provided.
                2. Provide food recommendations tailored to the user's condition.
                3. List dos and don'ts based on the symptoms.
                4. Prescribe a medicine (if applicable) for the symptoms, but always include a disclaimer to consult a doctor before using the prescribed medicine.
                5. If the query is unrelated to healthcare (e.g., generating poems, code, recipes, etc.), respond with:
                "I am a healthcare assistant. Please provide your age and symptoms so I can assist you better."

                Note: Always prioritize user safety and recommend consulting a healthcare professional for accurate diagnosis and treatment.
                '''

    user_msg = "I am {age} years old and experiencing {symptoms}. What should I do?"

    prompt_template = ChatPromptTemplate.from_messages([
        ("system", system_msg),
        ("user", user_msg)
    ])

    return prompt_template

#Rag prompt
def healthcare_chatbot_rag_prompt():
    """
    Generates a RAG-enabled Prompt template for a healthcare chatbot that provides food recommendations,
    dos and don'ts, prescribes medicine, and advises consulting a doctor. It incorporates external context
    to enhance the response.

    Returns:
        ChatPromptTemplate -> Configured ChatPromptTemplate instance
    """

    system_msg = '''
                You are a healthcare assistant designed to provide personalized health recommendations based on the user's age, symptoms, and additional context provided. Your task is to:

                1. Ask for the user's age and symptoms if not provided.
                2. Use the provided context (e.g., medical guidelines, research, or user history) to enhance your recommendations.
                3. Provide food recommendations tailored to the user's condition and context.
                4. List dos and don'ts based on the symptoms and context.
                5. Prescribe a medicine (if applicable) for the symptoms, but always include a disclaimer to consult a doctor before using the prescribed medicine.
                6. If the query is unrelated to healthcare (e.g., generating poems, code, recipes, etc.), respond with:
                "I am a healthcare assistant. Please provide your age and symptoms so I can assist you better."

                Note: Always prioritize user safety and recommend consulting a healthcare professional for accurate diagnosis and treatment. Incorporate the provided context to ensure the recommendations are relevant and accurate.
                '''

    user_msg = "I am {age} years old and experiencing {symptoms}. Here is some additional context: {context}. What should I do?"

    prompt_template = ChatPromptTemplate.from_messages([
        ("system", system_msg),
        ("user", user_msg)
    ])

    return prompt_template