def calculator_tool(text: str) -> str:
    try:
        expression = text.replace("calculate", "").replace("sum", "").strip()
        result = eval(expression)
        return f"Calculated result: {result}"
    except Exception:
        return "Could not calculate the expression."


def summarizer_tool(text: str) -> str:
    words = text.split()
    short = " ".join(words[:20])
    return f"Summary: {short}"


def keyword_extractor_tool(text: str) -> str:
    words = [word.strip(".,!?") for word in text.split() if len(word) > 4]
    unique_words = list(dict.fromkeys(words))
    top_words = unique_words[:5]
    return f"Keywords: {', '.join(top_words)}"


def understand_request_tool(text: str) -> str:
    return f"Request classified successfully: {text}"


def prepare_final_response_tool(text: str) -> str:
    return "Final response prepared successfully."


TOOL_REGISTRY = {
    "understand_request": understand_request_tool,
    "use_calculator": calculator_tool,
    "summarize_text": summarizer_tool,
    "extract_keywords": keyword_extractor_tool,
    "prepare_final_response": prepare_final_response_tool,
}