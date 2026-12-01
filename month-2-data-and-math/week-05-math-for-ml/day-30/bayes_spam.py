# Day 30: Probability & Bayes' Theorem for Spam Filtering
# Write your implementation here once Stage 1 Q&A is complete.

def bayes_posterior(p_event:float,p_evidence_given_event:float,p_evidence_given_not_event:float)->float:
    p_not_event = 1.0 - p_event
    numerator = p_evidence_given_event * p_event
    p_evidence = numerator + (p_evidence_given_not_event*p_not_event)
    return (numerator / p_evidence)


print(f"{(bayes_posterior(p_event=.20,p_evidence_given_event=0.80,p_evidence_given_not_event=0.10))*100:.2f}%")
print(f"{(bayes_posterior(p_event=.05,p_evidence_given_event=0.90,p_evidence_given_not_event=0.10))*100:.2f}%")
emails = [
    ("free money win prize now", "spam"),
    ("claim your free gift card", "spam"),
    ("win cash free entry today", "spam"),
    ("urgent free offer click now", "spam"),
    ("are you free for lunch today", "ham"),
    ("meeting notes from yesterday", "ham"),
    ("compressor pressure report ready", "ham"),
    ("please review the code PR", "ham"),
    ("dinner plan for friday night", "ham"),
    ("project deadline moved to monday", "ham"),
]

def spam_probability_for_word(emails:list[tuple[str,str]],word:str) -> float:
    spam_emails = [text for text, label in emails if label == "spam"]
    ham_emails = [text for text, label in emails if label == "ham"]
    p_spam = len(spam_emails)/len(emails)
    p_word_given_spam = len([text for text in spam_emails if word in text.lower().split()]) / len(spam_emails)
    p_word_given_ham = len([text for text in ham_emails if word in text.lower().split()]) / len(ham_emails)
    if p_word_given_spam == 0 and p_word_given_ham == 0 :
        return 0.0
    return bayes_posterior(p_event=p_spam,p_evidence_given_event=p_word_given_spam,p_evidence_given_not_event=p_word_given_ham)


print(spam_probability_for_word(emails,"free"))
print(spam_probability_for_word(emails,"win"))
print(spam_probability_for_word(emails,"meeting"))