"""First call to Claude: send a prompt, print the answer and its real cost."""

from anthropic import Anthropic

MODEL = "claude-haiku-5-5"
INPUT_PRICE_PER_MTOK = 0.10  # USD
OUTPUT_PRICE_PER_MTOK = 0.50  # USD
TOKENS_PER_MTOK = 1_000_000

QUESTION = (
    "¿Qué es un arancel aduanero y cómo se calcula en Chile "
    "al importar una mercancía? Responde en unas 100 palabras."
)


def main() -> None:
    client = Anthropic()  # reads ANTHROPIC_API_KEY from the environment

    response = client.messages.create(
        model=MODEL,
        max_tokens=1024,
        messages=[{"role": "user", "content": QUESTION}],
        output_config={"effort": "low"},
    )

    for block in response.content:
        if block.type == "text":
            print(block.text)

    input_tokens = response.usage.input_tokens
    output_tokens = response.usage.output_tokens
    cost = (
        input_tokens * INPUT_PRICE_PER_MTOK / TOKENS_PER_MTOK
        + output_tokens * OUTPUT_PRICE_PER_MTOK / TOKENS_PER_MTOK
    )

    print("---")
    print(f"Stop reason: {response.stop_reason}")
    print(f"Tokens: input={input_tokens} output={output_tokens}")
    print(f"Cost: ${cost:.6f}")


if __name__ == "__main__":
    main()
