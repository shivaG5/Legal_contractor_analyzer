def risk_detect(clauses):
    flagged={}
    
    risk_keywords={
        "Termination":["terminate without notice","immediate termination","sole disceration"],
        "Liability":["not be liable","No responsibility","hold harmless"],
        "confidentiality":["no obligations","may disclose","not gurantee confidentiality"],
        "Payment terms":["delayed","upon approval","subjective terms"],
    }
    for title,text in clauses.items():
        risks=[]
        for keyword in risk_keywords.get(title,[]):
            risks=[]
            for keyword in risk_keywords.get(title,[]):
                if keyword.lower() in text.lower():
                    risks.append(keyword)
            if risks:
               flagged[title]={
                   "text":text,
                   "risk_keywords":risks
               }
    return flagged

