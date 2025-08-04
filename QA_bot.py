from transformers import pipeline

QA_pipeline=pipeline("question-answering",model="distilbert-base-cased-distilled-squad")

def answer_question(question,context):
    result=QA_pipeline(question=question,context=context)
    return result["answer"]