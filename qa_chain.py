from langchain.chains import RetrievalQA
from langchain.llms import HuggingFacePipeline
from transformers import pipeline

def get_answer(question, docs):
    qa_pipeline = pipeline(
        "question-answering",
        model="distilbert-base-cased-distilled-squad"
    )

    context = " ".join([doc.page_content for doc in docs])

    result = qa_pipeline(
        question=question,
        context=context
    )

    return result["answer"]
