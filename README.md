# PII Anonymizer for Polish Language

## Project Overview

This project delivers a complete pipeline for detecting and anonymizing sensitive personal data (PII) in Polish text. It was developed for the **"Dane bez twarzy"** challenge to support the training of the PLLUM model.

The repository contains both the **research artifacts** (manually created datasets, training notebooks) and a **production-ready Python library** for offline anonymization.

## Repository Contents

### Data & Results

-   **`annotations.json`**: A high-quality dataset gathered through **manual annotation**. We meticulously labeled hundreds of examples of Polish text to capture complex grammatical contexts (declensions, ambiguous locations) that regex-based solutions miss.
-   **`tags.json`**: A complete registry of all PII categories (tags) used during the annotation process (e.g., `{name}`, `{pesel}`, `{medical_info}`).
-   **`final_output.txt`**: A demonstration of the model's performance. This file contains the result of running our anonymizer on the raw input text provided by NASK.

### Documentation & Training

-   **`docs/NERka.ipynb`**: The training notebook. **Important:** This notebook is designed to be run on **Google Colab** (using a GPU). It handles the installation of training-specific dependencies, fine-tunes the Transformer model, and exports the final artifact.

---

## The `pii_anonymizer` Library

We have packaged our solution as a standalone, pip-installable Python library located in `pii_anonymizer_lib/`.

### Installation

1.  **Clone the repository:**

    ```bash
    git clone https://github.com/DjDister/hacknation.git
    cd hacknation/nask/ner/pii_anonymizer_lib
    ```

2.  **Install via pip:**
    ```bash
    pip install .
    ```

### Setup: Adding the Model

1.  Open `docs/NERka.ipynb` in Google Colab.
2.  Upload `annotations.json` and run the training.
3.  Download the resulting `my_ner_model.zip`.
4.  Unzip it and place the contents into:
    `hacknation/nask/ner/pii_anonymizer_lib/pii_anonymizer/model/`

### Usage Example

Once the model is in place, the library is ready to use in any Python script:

```python
from pii_anonymizer import Anonymizer

# The library automatically loads the model from its internal directory
anonymizer = Anonymizer()

# Process a single text string
text = "Nazywam się Jan Kowalski, mój PESEL to 90010112345."
print(anonymizer.anonymize_text(text))
# Output: "Nazywam się {name} {surname}, mój PESEL to {pesel}."

# OR Process a large file (memory-efficient streaming)
anonymizer.process_file("input.txt", "output_anonymized.txt")
```
