# Invoice OCR and question answering

The notebook uploads an invoice image, extracts text with Tesseract, and passes the OCR text to named-entity recognition and extractive question-answering pipelines. The NER model uses general-purpose labels. Verify extracted fields against the invoice before using them for payment or recordkeeping.

Open `invoice_ocr.ipynb` in Colab and run the setup cells to make Tesseract and the Python packages available. Upload a synthetic or authorized invoice image. The runtime needs access to the Hugging Face model weights if they are uncached.
