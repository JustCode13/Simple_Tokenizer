def get_string_char(tokens):
    final_char = []
    string_char = ""

    for token in tokens:
        if token["value"] == '"' or "'":
            string_char += token["value"]

        else:
            if string_char:
                final_char.append({"type": "STRING", "value": string_char})
                string_char = ""
            final_char.append(token)

    if string_char:
        final_char.append({"type": "STRING", "value": string_char})
    return final_char
