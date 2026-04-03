class OllamaSummarizer:
    def __init__(self, host, model):
        self.host = host
        self.model = model

    def summarize(self, text, start_page, end_page, focus_query):
        return f"Summary:\n{text[:500]}"