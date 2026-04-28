def join_digits(tokens):

    if not tokens:
        return None

    joined_tokens = []
    current_number = ""

    for token in tokens:
        if token.isdigit():
            current_number += token
        elif token in "+-*/()":
            if current_number:
                joined_tokens.append({"type": "NUMBER", "value": current_number})
                current_number = ""
            joined_tokens.append({"type": "OPERATOR", "value": token})
        else:
            if current_number:
                joined_tokens.append({"type": "NUMBER", "value": current_number})
                current_number = ""
            joined_tokens.append({"type": "UNKNOWN", "value": token})

    if current_number:
        joined_tokens.append({"type": "NUMBER", "value": current_number})
    return joined_tokens
