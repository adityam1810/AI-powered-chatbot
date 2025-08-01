from transformers import pipeline

def get_bot_response(context, question):
    qa_pipeline = pipeline("question-answering")  # ← move this line inside
    result = qa_pipeline(question=question, context=context)
    return result['answer']
