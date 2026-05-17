from openai import OpenAI
from config import OPENAI_API_KEY, VECTOR_STORE_NAME

client = OpenAI(api_key=OPENAI_API_KEY)


def create_vector_store(name: str = VECTOR_STORE_NAME):
    """Creates a new vector store on OpenAI and returns it."""
    vector_store = client.vector_stores.create(name=name)
    print(f"✅ Vector store created: {vector_store.id}")
    return vector_store


def upload_file_to_vector_store(vector_store_id: str, file_handle) -> str:
    """
    Uploads and indexes a file into an existing vector store.
    Waits until indexing is complete before returning.

    Args:
        vector_store_id: The ID of the target vector store.
        file_handle: An open binary file object.

    Returns:
        The vector-store-file record ID.
    """
    vs_file = client.vector_stores.files.upload_and_poll(
        vector_store_id=vector_store_id,
        file=file_handle,
    )
    print(f"✅ File indexed. Status: {vs_file.status}")
    return vs_file.id


def delete_vector_store(vector_store_id: str):
    """Deletes the vector store (removes the search index)."""
    client.vector_stores.delete(vector_store_id)
    print(f"🗑️  Deleted vector store: {vector_store_id}")


def delete_uploaded_files(file_ids: list):
    """Deletes raw uploaded files from OpenAI storage."""
    for fid in file_ids:
        try:
            client.files.delete(fid)
            print(f"🗑️  Deleted file: {fid}")
        except Exception as e:
            print(f"⚠️  Could not delete file {fid}: {e}")