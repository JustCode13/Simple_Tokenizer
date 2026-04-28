def first_clean(source_text):
    token_list = []
    for ch in source_text:
        if ch.isspace():
            continue
        else:
            token_list.append(ch)
    return token_list
