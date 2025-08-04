from extract import extract_txt
from clause_text import extract_clause,analyzer_entites
import json
from risk_detect import risk_detect
from summarize import summarize_clauses
from QA_bot import answer_question

filepath="C:\\Users\\SHIVA KUMAR\\pro56\\NLP\\contracts\\sample_contract.docx"
text = extract_txt(filepath)
if text.strip():
    clauses=extract_clause(text)
    for title,content in clauses.items():
        print(f"\n {title}:\n{content}")
else:
    print("Failed or unsupported file")
        
expected={
    "Termination","Confidentiality Information","Non-competiton and non-solicitation","Governing law",
    "payment Terms","Libaility","Arbitration"
}
found=set(clauses.keys())
missing=expected-found

print("\n🔍 Clauses check:")
if missing:
    print("\n Missing Important Clauses")
    for m in missing:
        print(f" -{m}")
    else:
        print("\n All expected clauses are present ")
   
analyzer_entites(clauses)

with open ("Output_clauses.json","w")as f:
    json.dump(clauses,f,indent=4)
    
print("\n ✅ Clauses saved to the output_clauses.json")

print("\n Risky Clauses Detected")
flagged=risk_detect(clauses)
for title,info in flagged.items():
    print(f"\n--{title} clauses has potential risks:")
    print(f"--found Keywords:{info['risk_keywords']}")
    print(f"--Clauses content:{info['text']}")
    
summaries=summarize_clauses(clauses)
print("\n clauses summarises:")
for title, summary in summaries.items():
    print(f"\n-{title}:\n {summary}")
    
print("Any questions:-")
while True:
    userquestions=input("Your question:")
    if userquestions.lower()=="exit":
        break
    answer=answer_question(userquestions,text)
    print("Answers:",answer)

# print("\n📄 Extracted Text (First 500 characters):\n")
# print(text[:500])  # Preview part of the contract
  