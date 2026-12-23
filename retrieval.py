import re

def find_reference(error, issues):
    normalized_error = error.lower()
    query_words = set(re.findall(r"\w+", normalized_error))
    query_words -= {"no", "module", "named"}
    best_record = None
    best_score = 2

    for keyword, record in issues.items():
        search_terms = [keyword, *record.get("aliases", [])]
        if any(term in normalized_error for term in search_terms):
            return record

        reference_words = set(re.findall(r"\w+", " ".join(search_terms)))
        score = len(query_words & reference_words)
        if score > best_score:
            best_record = record
            best_score = score

    return best_record if best_record is not None else "No matching issue found."
