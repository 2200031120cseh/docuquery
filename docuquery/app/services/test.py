import unittest
from app.services.ask_pdf import answer_question_from_pdf
from app.services.pdf_summary import summarize_pdf_text
from app.services.text_ner import extract_named_entities
from app.services.semantic_index import index_pdf_content

class TestServices(unittest.TestCase):

    def setUp(self):
        self.sample_text = "Apple is a technology company headquartered in California. Steve Jobs founded Apple."
        self.question = "What is Apple?"

    def test_answer_question_from_pdf(self):
        response = answer_question_from_pdf(self.sample_text, self.question)
        self.assertIsInstance(response, str)

    def test_summarize_pdf_text(self):
        summary = summarize_pdf_text(self.sample_text)
        self.assertTrue(summary)
        self.assertIsInstance(summary, str)

    def test_extract_named_entities(self):
        result = extract_named_entities(self.sample_text)
        self.assertIn("entities", result)
        self.assertIsInstance(result["entities"], list)

    def test_index_pdf_content(self):
        index = index_pdf_content(self.sample_text)
        self.assertIn("document_length", index)
        self.assertIn("keywords", index)

if __name__ == '__main__':
    unittest.main()
