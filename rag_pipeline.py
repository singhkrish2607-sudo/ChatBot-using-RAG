from openai import OpenAI
from config import OPENAI_API_KEY, MODEL_NAME, MAX_NUM_RESULTS

client = OpenAI(api_key=OPENAI_API_KEY)

STRICT_LIBRARIAN_INSTRUCTIONS = """
You are a strict documentation assistant.

Rules:
1) Answer ONLY using information found in the provided internal documents via file_search.
2) If you cannot find the answer in those documents, reply exactly:
   "I could not find that information in the internal documents."
3) Do not use outside knowledge. Do not guess.
4) If the user asks something unrelated to the documents, follow rule #2.
"""


def create_conversation():
    """Creates a new server-side conversation for multi-turn memory."""
    conversation = client.conversations.create()
    print(f"✅ Conversation started. ID: {conversation.id}")
    return conversation


def ask_bot(user_question: str, conversation_id: str, vector_store_id: str):
    """
    Standard RAG query — answers using documents but may use general knowledge
    if the answer is not found in the files.
    """
    print(f"\nUser: {user_question}")
    print("🔍 Searching files...")

    response = client.responses.create(
        model=MODEL_NAME,
        conversation=conversation_id,
        input=[
            {
                "role": "user",
                "content": [{"type": "input_text", "text": user_question}],
            }
        ],
        tools=[
            {
                "type": "file_search",
                "vector_store_ids": [vector_store_id],
                "max_num_results": MAX_NUM_RESULTS,
            }
        ],
    )

    answer = getattr(response, "output_text", "") or ""

    # Extract citations (source filenames)
    citations = []
    for item in getattr(response, "output", []) or []:
        if getattr(item, "type", None) != "message":
            continue
        for content in getattr(item, "content", []) or []:
            if getattr(content, "type", None) != "output_text":
                continue
            for ann in getattr(content, "annotations", []) or []:
                if getattr(ann, "type", None) == "file_citation":
                    fn = getattr(ann, "filename", None)
                    if fn and fn not in citations:
                        citations.append(fn)

    print(f"\nAI: {answer.strip()}")
    if citations:
        print("\n--- Sources ---")
        for i, fn in enumerate(citations, start=1):
            print(f"[{i}] {fn}")
    print("-" * 50)


def ask_bot_strict(user_question: str, conversation_id: str, vector_store_id: str):
    """
    Strict Librarian Mode — the bot ONLY answers using documents.
    If the answer is not found, it refuses with a standard message.
    """
    print(f"\nUser: {user_question}")
    print("🔍 Searching (strict mode)...")

    response = client.responses.create(
        model=MODEL_NAME,
        conversation=conversation_id,
        input=[{"role": "user", "content": user_question}],
        instructions=STRICT_LIBRARIAN_INSTRUCTIONS,
        tool_choice="required",
        tools=[
            {
                "type": "file_search",
                "vector_store_ids": [vector_store_id],
                "max_num_results": MAX_NUM_RESULTS,
            }
        ],
    )

    answer = getattr(response, "output_text", "") or ""
    print(f"\nAI (strict): {answer.strip()}")
    print("-" * 50)




# For Flask app, we will return the answer instead of printing it.

def ask_bot_flask(user_question: str, conversation_id: str, vector_store_id: str) -> str:
    """Returns answer as string for Flask."""
    response = client.responses.create(
        model=MODEL_NAME,
        conversation=conversation_id,
        input=[
            {
                "role": "user",
                "content": [{"type": "input_text", "text": user_question}],
            }
        ],
        tools=[
            {
                "type": "file_search",
                "vector_store_ids": [vector_store_id],
                "max_num_results": MAX_NUM_RESULTS,
            }
        ],
    )
    return getattr(response, "output_text", "") or "No answer found."


def ask_bot_strict_flask(user_question: str, conversation_id: str, vector_store_id: str) -> str:
    """Strict mode — returns answer as string for Flask."""
    response = client.responses.create(
        model=MODEL_NAME,
        conversation=conversation_id,
        input=[{"role": "user", "content": user_question}],
        instructions=STRICT_LIBRARIAN_INSTRUCTIONS,
        tool_choice="required",
        tools=[
            {
                "type": "file_search",
                "vector_store_ids": [vector_store_id],
                "max_num_results": MAX_NUM_RESULTS,
            }
        ],
    )
    return getattr(response, "output_text", "") or "No answer found."