"""
main.py — Entry point for the RAG Chatbot project.

Run this file with:
    python main.py
"""

from data_loader import get_file_from_user, load_local_file
from vector_store import (
    create_vector_store,
    upload_file_to_vector_store,
    delete_vector_store,
    delete_uploaded_files,
)
from rag_pipeline import create_conversation, ask_bot, ask_bot_strict


def main():
    print("=" * 55)
    print("   End-to-End RAG Chatbot (OpenAI SDK)")
    print("=" * 55)

    # ── Step 1: User provides their file ──────────────────────
    doc_path = get_file_from_user()

    # ── Step 2: Create vector store & upload document ──────────
    vector_store = create_vector_store()
    uploaded_file_ids = []

    with load_local_file(doc_path) as f:
        file_id = upload_file_to_vector_store(vector_store.id, f)
        uploaded_file_ids.append(file_id)

    # ── Step 3: Start a conversation (multi-turn memory) ───────
    conversation = create_conversation()

    # ── Step 4: Chat loop — user types questions at runtime ────
    print("\n💬 CHAT WITH YOUR DOCUMENT")
    print("=" * 55)
    print("Type 'strict' to switch to Strict Librarian Mode.")
    print("Type 'normal' to switch back to Normal Mode.")
    print("Type 'exit' to quit.\n")

    mode = "normal"

    while True:
        user_question = input("Ask the Question: ").strip()

        if not user_question:
            continue

        if user_question.lower() == "exit":
            break

        elif user_question.lower() == "strict":
            mode = "strict"
            print("🔒 Switched to Strict Librarian Mode.\n")
            continue

        elif user_question.lower() == "normal":
            mode = "normal"
            print("📋 Switched to Normal Mode.\n")
            continue

        if mode == "normal":
            ask_bot(user_question, conversation.id, vector_store.id)
        else:
            ask_bot_strict(user_question, conversation.id, vector_store.id)

    # ── Step 5: Cleanup choice ─────────────────────────────────
    print("\n🧹 CLEANUP")
    print("=" * 55)
    choice = input("Do you want to delete your cloud data? (yes/no): ").strip().lower()

    if choice == "yes":
        delete_vector_store(vector_store.id)
        delete_uploaded_files(uploaded_file_ids)
        print("✅ Cleanup complete.")
    else:
        print(f"⚠️  Skipped cleanup. Vector store ID saved: {vector_store.id}")

    print("\n✅ Done!")


if __name__ == "__main__":
    main()