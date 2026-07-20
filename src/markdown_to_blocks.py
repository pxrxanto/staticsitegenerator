def markdown_to_blocks(markdown: str) -> list[str]:
    raw_blocks = markdown.split("\n\n")
    blocks = []

    for raw_block in raw_blocks:
        stripped = raw_block.strip()
        if stripped != "":
            blocks.append(stripped)

    return blocks