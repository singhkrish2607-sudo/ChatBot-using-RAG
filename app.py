import os
from flask import Flask, render_template, request, jsonify, session
from data_loader import load_local_file
from vector_store import create_vector_store, upload_file_to_vector_store, delete_vector_store, delete_uploaded_files
from rag_pipeline import create_conversation, ask_bot_flask, ask_bot_strict_flask

app = Flask(__name__)
app.secret_key = "rag_chatbot_secret"

# Global state
vector_store = None
conversation = None
uploaded_file_ids = []


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload():
    global vector_store, conversation, uploaded_file_ids

    if "file" not in request.files:
        return jsonify({"error": "No file provided"}), 400

    file = request.files["file"]

    if file.filename == "":
        return jsonify({"error": "No file selected"}), 400

    ext = os.path.splitext(file.filename)[1].lower()
    if ext not in [".pdf", ".txt"]:
        return jsonify({"error": "Only PDF and TXT files are supported"}), 400

    # Save file temporarily
    temp_path = os.path.join("uploads", file.filename)
    os.makedirs("uploads", exist_ok=True)
    file.save(temp_path)

    # Upload to vector store
    vector_store = create_vector_store()
    uploaded_file_ids = []

    with load_local_file(temp_path) as f:
        file_id = upload_file_to_vector_store(vector_store.id, f)
        uploaded_file_ids.append(file_id)

    # Start conversation
    conversation = create_conversation()

    return jsonify({
        "message": f"✅ File '{file.filename}' uploaded successfully!",
        "vector_store_id": vector_store.id
    })


@app.route("/chat", methods=["POST"])
def chat():
    global vector_store, conversation

    if not vector_store or not conversation:
        return jsonify({"error": "Please upload a file first!"}), 400

    data = request.get_json()
    question = data.get("question", "").strip()
    mode = data.get("mode", "normal")

    if not question:
        return jsonify({"error": "Please enter a question"}), 400

    if mode == "strict":
        answer = ask_bot_strict_flask(question, conversation.id, vector_store.id)
    else:
        answer = ask_bot_flask(question, conversation.id, vector_store.id)

    return jsonify({"answer": answer})


@app.route("/cleanup", methods=["POST"])
def cleanup():
    global vector_store, uploaded_file_ids

    if not vector_store:
        return jsonify({"error": "Nothing to clean up"}), 400

    delete_vector_store(vector_store.id)
    delete_uploaded_files(uploaded_file_ids)

    vector_store = None
    uploaded_file_ids = []

    return jsonify({"message": "✅ Cleanup complete!"})


if __name__ == "__main__":
    app.run(debug=True)