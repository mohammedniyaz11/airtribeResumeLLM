# LLM File Assistant

## Overview

LLM File Assistant is a Python-based application that demonstrates **LLM Tool Calling (Function Calling)** with local Large Language Models using **Ollama**.

The assistant can interact with files by selecting and executing predefined tools based on natural language queries.

Supported file formats:

* PDF
* DOCX
* TXT

---

## Features

### File System Tools

* Read PDF, DOCX, and TXT files
* List files in a directory
* Search keywords inside files
* Write content into new files
* Automatic directory creation
* File metadata support
* Graceful error handling

### LLM Integration

* Uses Ollama (Llama 3.2)
* Local execution (No OpenAI API required)
* Tool selection based on user prompts
* JSON-based function calling
* Interactive command-line assistant

---

## Project Structure

```text
project/
│
├── resumes/
│   ├── john.pdf
│   ├── alice.docx
│   ├── bob.txt
│
├── output/
│
├── fs_tools.py
├── llm_file_assistant.py
├── test.py
├── requirements.txt
└── README.md
```

---

## Requirements

* Python 3.10+
* Ollama
* Llama 3.2 model

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Install Ollama

Download and install Ollama.

After installation, pull the model:

```bash
ollama pull llama3.2
```

Verify the model:

```bash
ollama list
```

---

## Start Ollama

```bash
ollama serve
```

If you receive:

```
address already in use
```

the Ollama server is already running.

---

## Running the Project

### Test File Tools

```bash
python test.py
```

### Run the Assistant

```bash
python llm_file_assistant.py
```

---

## Supported Commands

Examples:

```
List all resumes
```

```
Read resumes/john.pdf
```

```
Search Python in resumes/john.pdf
```

```
Write Hello World into output/test.txt
```

---

## File Tools

### read_file(filepath)

Reads PDF, DOCX, and TXT files.

Returns:

* File content
* File name
* File size
* Extension

---

### list_files(directory, extension=None)

Lists files inside a directory.

Supports optional extension filtering.

Returns:

* File name
* Path
* Size
* Last modified date

---

### search_in_file(filepath, keyword)

Performs case-insensitive keyword search.

Returns:

* Number of matches
* Matching positions
* Context around each match

---

### write_file(filepath, content)

Creates directories if required.

Writes content into a file.

Returns success or failure.

---

## Technologies Used

* Python
* Ollama
* Llama 3.2
* PyPDF2
* python-docx
* Requests

---

## Sample Workflow

1. User enters a natural language query.
2. Query is sent to the LLM.
3. LLM selects the appropriate tool.
4. Python executes the selected tool.
5. The result is displayed to the user.

---

## Learning Objectives

This project demonstrates:

* LLM Tool Calling
* Function Calling
* File System Automation
* PDF/DOCX Parsing
* Structured Tool Interfaces
* Prompt Engineering
* Local LLM Integration
* Python Programming

---

## Future Improvements

* Resume summarization
* Resume ranking based on job descriptions
* Vector search using embeddings
* Support for multiple LLM providers
* Web interface using Streamlit or Flask

---

## Author

Mohammed Niyaz
