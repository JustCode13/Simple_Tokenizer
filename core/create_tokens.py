def get_final_tokens(tokens):

    first_tokens = []
    current_number = ""

    for index, token in enumerate(tokens):

        if token.isdigit():
            if (
                index > 0
                and tokens[index - 1].isalpha()
                or tokens[index - 1].isdigit()
                or tokens[index - 1] == "_"
                or index < len(tokens) - 1
                and tokens[index + 1].isalpha()
                or tokens[index + 1].isdigit()
                or tokens[index + 1] == "_"
            ):
                first_tokens.append({"type": "UNKNOWN", "value": token})

            else:
                current_number += token

        elif token in "+-*/=":
            if current_number:
                first_tokens.append({"type": "NUMBER", "value": current_number})
                current_number = ""

            first_tokens.append({"type": "OPERATOR", "value": token})

        else:
            if current_number:
                first_tokens.append({"type": "NUMBER", "value": current_number})
                current_number = ""

            first_tokens.append({"type": "UNKNOWN", "value": token})

    if current_number:
        first_tokens.append({"type": "NUMBER", "value": current_number})

    second_tokens = []
    current_string_char = ""
    in_string = False
    string_quote_char = ""

    for token in first_tokens:

        if token["value"] in ("'", '"'):

            if not in_string:
                # Start string
                in_string = True
                string_quote_char = token["value"]
                current_string_char += token["value"]

            elif token["value"] == string_quote_char:
                # End string
                current_string_char += token["value"]

                second_tokens.append({"type": "STRING", "value": current_string_char})

                current_string_char = ""
                in_string = False
                string_quote_char = ""

            else:
                # Quote inside string (different type)
                current_string_char += token["value"]

        elif in_string:
            current_string_char += token["value"]

        else:
            second_tokens.append(token)

    # leftover safety
    if current_string_char:
        second_tokens.append({"type": "STRING", "value": current_string_char})

    third_tokens = []
    current_bracket_char = ""
    in_brackets = False
    bracket_depth = 0

    for token in second_tokens:
        if token["value"] in ("([{"):
            current_bracket_char += token["value"]
            bracket_depth += 1
        elif token["value"] in (")]}"):
            bracket_depth -= 1
            if current_bracket_char:
                current_bracket_char += token["value"]
                third_tokens.append({"type": "BRACKETS", "value": current_bracket_char})
                current_bracket_char = ""
        elif bracket_depth > 0:
            current_bracket_char += token["value"]
        else:
            if current_bracket_char:
                third_tokens.append({"type": "BRACKETS", "value": current_bracket_char})
                current_bracket_char = ""
            third_tokens.append(token)

    if current_bracket_char:
        third_tokens.append({"type": "BRACKETS", "value": current_bracket_char})

    final = []
    current_identifier = ""

    for token in third_tokens:
        if token["value"].isalnum() or token["value"] == "_":
            if token["type"] == "UNKNOWN":
                current_identifier += token["value"]
            else:
                final.append(token)
        else:
            if current_identifier:
                final.append({"type": "IDENTIFIER", "value": current_identifier})
                current_identifier = ""
            final.append(token)

    if current_identifier:
        final.append({"type": "IDENTIFIER", "value": current_identifier})

    return final
