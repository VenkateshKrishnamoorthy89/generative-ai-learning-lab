# Generative AI Learning Lab

Four practical implementations for document processing, model fine-tuning, data access, and review classification.

## Application catalog

| Application | Business use case | Technologies |
| --- | --- | --- |
| [Invoice OCR and question answering](applications/invoice-ocr/README.md) | Review invoice fields for accounts payable. | Tesseract, Pillow, Transformers |
| [Food delivery chatbot fine-tuning](applications/food-delivery-chatbot/README.md) | Prototype a support chatbot for delivery conversations. | DistilGPT-2, PyTorch, Hugging Face Transformers and Datasets |
| [Natural language to SQL](applications/natural-language-sql/README.md) | Explore ad hoc reporting questions against a sample database. | SQLite, LangChain, FAISS, OpenAI |
| [Review sentiment analysis](applications/review-sentiment/README.md) | Classify review text for customer support triage. | Streamlit, Google Gen AI SDK, Gemini |

## Related standalone project

[Multilingual Text Translator and Speech Generator](https://github.com/VenkateshKrishnamoorthy89/Text_Translation_App_Python) demonstrates document extraction, LLM-powered translation and speech generation in Streamlit.

## Setup

Open each application's README for its entry point, dependencies, and input requirements. Run notebooks from their application directories. Set any required credentials in the shell or notebook kernel using the names in `.env.example`. The template is a reference for environment variable names. Dependencies are documented per application, since the selected originals provide no dependency manifests.

The food delivery chatbot includes its input CSV. Invoice OCR accepts an image you supply, natural language to SQL creates its own sample database, and review sentiment analysis accepts text entered in the app.

## Validation

Offline validation passed for three notebook v4 JSON structures, 20 notebook Python cells, and one standalone Python script. The syntax check skipped 9 notebook shell-command lines and included empty cells. All notebook outputs and execution counts were cleared. The environment example, ignore rules, file inventory, and secret-pattern scan passed. No application, training job, dependency installation, or API request was run.

The food delivery CSV passed strict parsing, expected-column and non-empty-field checks for all 77 records, and a basic sensitive-data pattern scan.

## Acknowledgment

The author built these applications with ChatGPT assistance as part of a course training.
