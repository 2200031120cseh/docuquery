def summarize_pdf_text(text: str) -> str:
    # Placeholder summarizer: return first 2 lines
    lines = text.split('\n')
    return '\n'.join(lines[:2]) if len(lines) >= 2 else text
