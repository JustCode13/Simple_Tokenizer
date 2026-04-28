from core.input import get_input
from utils.tokens_type import TokenType, Token
from core.first_clean import first_clean
from core.join_digits import join_digits
from core.join_identifier import join_identifiers
from core.get_string_char import get_string_char
from core.create_tokens import get_final_tokens


def main():
    source_text = get_input()
    # # print(f"Input expression: {source_text}")
    # print(f"Input expression: {source_text}")
    cleaned_tokens = first_clean(source_text)
    # # print(f"Cleaned tokens: {cleaned_tokens}")
    # joined_tokens = join_digits(cleaned_tokens)
    # # print(f"Joined tokens: {joined_tokens}")
    # final_tokens = join_identifiers(joined_tokens)
    # print(f"Final tokens: {final_tokens}")
    # final_tokens = get_string_char(final_tokens)
    # print(f"Final tokens with string characters: {final_tokens}")
    final_tokens = get_final_tokens(cleaned_tokens)

    print(f"Final tokens: ")
    for token in final_tokens:
        print(f"Type: {token['type']}, Value: {token['value']}")


if __name__ == "__main__":
    main()
