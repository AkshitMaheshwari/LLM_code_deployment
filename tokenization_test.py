import tiktoken


def count_tokens(model: str, text: str) -> int:
    """Count the number of tokens for a given text and model."""
    try:
        # Load the tokenizer for the specified model
        encoding = tiktoken.encoding_for_model(model)
        # Encode the text and return the number of tokens
        return len(encoding.encode(text))
    except Exception as e:
        print(f"Error: {e}")
        return -1


if __name__ == "__main__":
    # Define the model and input text
    model = "gpt-4o-mini"
    text = (
        "List only the valid English words from these: ZISmhAUiu, yBq, UPnsrr, A, f2lRk5, 36, "
        "uEze1XF, aOiglzd, l1G86vTeLH, ejvdoI, n6Fu38lg6z, sJiuO, y5D7p, sAXtC0g, LVa0N, 3Dsn63, "
        "gMygeY, g0t555Eft, rLrhQ, FhtXCYFgRv, vt, do, wjDYOT, IMDr, havmKKQ, sZR9BI, 4, Fw4, qcgKEgH, "
        "s, SbigVf, RVmlMk0wHk, MIuFUfJN, Vf, RLGXA6, wgumfWDau, rxK, 5srZRI, NlkyAGzyo, YPCwRD, QSUYpG, "
        "1SCcNSPpn, qEXTMHUu, Y4d, lv, 2mpz1EIq2, ch5QDxZhl, XYoXNOMew, gVUVlQW, SrMDNfc, CVQKph8, 4Y6bP1, "
        "6jkOAkv, zOTAYIi4, Ov, AHGB7V, JaS, XSEKrmq47, qG6, D7kIwEC5H, HxZq, SlD192m, VnfuG7, R4S, i9u, N, "
        "Hry, XYh8I8hIN, qavXDu3"
    )

    # Count the tokens
    token_count = count_tokens(model, text)

    # Print the result
    if token_count != -1:
        print(f"Number of tokens: {token_count}")
    else:
        print("Failed to count tokens.")
