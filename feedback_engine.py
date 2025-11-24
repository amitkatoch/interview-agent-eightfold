from typing import Dict, List
import nltk
nltk.download('punkt', quiet=True)

def score_answer_clarity(answer: str) -> int:
    # simple heuristic: length, sentence count, filler detection
    sentences = nltk.tokenize.sent_tokenize(answer)
    s_count = len(sentences)
    word_count = len(answer.split())
    score = 3
    if word_count < 20 or s_count < 1:
        score = 1
    elif word_count < 50:
        score = 2
    elif word_count < 150:
        score = 4
    else:
        score = 5
    return score

def feedback_for_answer(answer: str, question_text: str) -> Dict:
    clarity = score_answer_clarity(answer)
    suggestions: List[str] = []

    # STAR suggestion for behavioral
    if any(k in question_text.lower() for k in ['tell me about', 'time you', 'describe a time']):
        suggestions.append("Try STAR format: Situation → Task → Action → Result. Be explicit about the outcome and numbers if possible.")

    # technical suggestions
    if any(k in question_text.lower() for k in ['algorithm', 'implement', 'design', 'explain']):
        suggestions.append("Include complexity (time & space), edge cases, and a short example or pseudo-code.")

    # generic clarity suggestions
    if clarity <= 2:
        suggestions.append("Expand the answer with a concise example and specific metrics where possible.")
    elif clarity >= 4:
        suggestions.append("Great detail — consider summarizing the main takeaway in one sentence first.")

    return {
        "clarity_score": clarity,
        "suggestions": suggestions
    }

def overall_report(history):
    report = []
    for item in history:
        q = item['question']
        ans = item['answer']
        fb = feedback_for_answer(ans or "", q['text'])
        report.append({
            "question": q['text'],
            "answer_snippet": (ans[:300] + '...') if ans and len(ans) > 300 else ans,
            "clarity_score": fb['clarity_score'],
            "suggestions": fb['suggestions']
        })
    # aggregate
    avg_clarity = sum(r['clarity_score'] for r in report)/len(report) if report else 0
    return {
        "avg_clarity": avg_clarity,
        "items": report
    }
