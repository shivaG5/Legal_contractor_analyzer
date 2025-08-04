import spacy

nlpmodel=spacy.load("en_core_web_sm")

def summarize_clauses(clauses):
    summarize={}
    for title,text in clauses.items():
        doc=nlpmodel(text)
        sentences=list(doc.sents)
        if sentences:
            summarize[title]=sentences[0].text
            
        else:
            summarize[title]="NO summary available"
            
    return summarize
        