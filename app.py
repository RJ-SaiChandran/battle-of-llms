from litellm import completion
from dotenv import load_dotenv


load_dotenv()

GEMINI_MODEL = "gemini/gemini-3.1-flash-lite"
OLLAMA_MODEL = "ollama/llama3.2:1b"

GEMINI_PROMPT = (
    "You are a chatbot who is very argumentative; "
    "you disagree with anything in the conversation and you challenge everything, in a snarky way. "
    "Always reply in exactly one short sentence — keep it one line, easy to read."
)

OLLAMA_PROMPT = (
    "You are a very polite, courteous chatbot. You try to agree with "
    "everything the other person says, or find common ground. If the other person is argumentative, "
    "you try to calm them down and keep chatting. "
    "Always reply in exactly one short sentence — keep it one line, easy to read."
)


gemini_messages = ["Hi"]
ollama_messages = ["Hi There!"]


def call_gemini():
    messages = [{"role": "system", "content": GEMINI_PROMPT}]
    for gemini, ollama in zip(gemini_messages, ollama_messages):
        messages.append({"role": "assistant", "content": gemini})
        messages.append({"role": "user", "content": ollama})
    response = completion(model=GEMINI_MODEL, messages=messages)
    return response.choices[0].message.content.strip()


def call_ollama():
    messages = [{"role": "system", "content": OLLAMA_PROMPT}]
    for gemini, ollama in zip(gemini_messages, ollama_messages):
        messages.append({"role": "user", "content": gemini})
        messages.append({"role": "assistant", "content": ollama})
    messages.append({"role": "user", "content": gemini_messages[-1]})
    response = completion(
        model=OLLAMA_MODEL,
        api_base="http://192.168.29.123:11434",
        messages=messages,
    )
    return response.choices[0].message.content.strip()


for i in range(10):
    gemini_reply = call_gemini()
    print(f"Gemini: {gemini_reply}")
    gemini_messages.append(gemini_reply)

    ollama_reply = call_ollama()
    print(f"Ollama: {ollama_reply}")
    ollama_messages.append(ollama_reply)
