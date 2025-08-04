import os
import re
import spacy

nlp=spacy.load("en_core_web_sm")
def extract_clause(contract_txt):
    """Splits contracts into '1.Termination' and returns a dictionary with clauses titles and content"""
    clause_pattern=re.compile(r'(?P<title>\d+\.\s+[A-Za-z]+)\n(?P<text>.*?)(?=\n\d+\.|$)',re.DOTALL)
    clauses={}
    for match in clause_pattern.finditer(contract_txt):
        title=match.group('title').strip()
        content=match.group('text').strip()
        clauses[title]=content
        
    parsed_clause={title:nlp(text) for title,text in clauses.items() }
    
    return{title.split(".",1)[1]:doc.text for title ,doc in parsed_clause.items()}

def analyzer_entites(clauses):
    for title,content in clauses.items():
        doc=nlp(content)
        print(f"\n Entites in {title}")
        for ent in doc.ents:
            print(f"-{ent.text}({ent.label_})")

if __name__=="__main__":
        
    example_text = """
       Service Agreement

        1. Termination
        Either party may terminate this agreement with 30 days written notice.

        2. Confidentiality
        All data and information exchanged shall remain confidential.

        3. Governing Law
        This agreement shall be governed by the laws of California.

        4. Liability
        The service provider shall not be liable for indirect damages.

        5. Arbitration
        Disputes will be resolved by arbitration in San Francisco.
        """
    
    extracted = extract_clause(example_text)
    for clause_title, content in extracted.items():
     print(f"\n{clause_title}:\n{content}")
     
    analyzer_entites(extracted)
     
