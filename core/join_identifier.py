def join_identifiers(tokens):
    if not tokens:
        return None

    joined_tokens = []
    current_identifier = ""

    for token in tokens:
        if token["value"].isalnum() or token == "_":
            if token["value"] == '"' or token["value"] == "'":
                in_string = True
            if token["type"] == "UNKNOWN" or not in_string:
                current_identifier += token["value"]
            joined_tokens.append(token)
        else:
            if current_identifier:
                joined_tokens.append(
                    {"type": "IDENTIFIER", "value": current_identifier}
                )
                current_identifier = ""
            joined_tokens.append({"type": "OPERATOR", "value": token["value"]})

    if current_identifier:
        joined_tokens.append({"type": "IDENTIFIER", "value": current_identifier})
    return joined_tokens
