import os
from pathlib import Path
from datetime import datetime
from docx import Document
from PyPDF2 import PdfReader


class FileTools:

    @staticmethod
    def read_file(filepath: str) -> dict:
        """
        Read TXT, PDF and DOCX files.
        """

        try:
            if not os.path.exists(filepath):
                return {
                    "success": False,
                    "error": "File does not exist."
                }

            extension = Path(filepath).suffix.lower()

            content = ""

            if extension == ".txt":
                with open(filepath, "r", encoding="utf-8") as f:
                    content = f.read()

            elif extension == ".pdf":
                reader = PdfReader(filepath)

                for page in reader.pages:
                    text = page.extract_text()
                    if text:
                        content += text + "\n"

            elif extension == ".docx":
                document = Document(filepath)

                for para in document.paragraphs:
                    content += para.text + "\n"

            else:
                return {
                    "success": False,
                    "error": f"Unsupported file type: {extension}"
                }

            return {
                "success": True,
                "filename": os.path.basename(filepath),
                "filepath": filepath,
                "extension": extension,
                "size": os.path.getsize(filepath),
                "content": content
            }

        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }

    @staticmethod
    def list_files(directory: str, extension: str = None):
        """
        List files in directory.
        """

        try:

            if not os.path.exists(directory):
                return []

            files = []

            for file in os.listdir(directory):

                full_path = os.path.join(directory, file)

                if os.path.isfile(full_path):

                    if extension:
                        if not file.lower().endswith(extension.lower()):
                            continue

                    files.append({
                        "name": file,
                        "path": full_path,
                        "size": os.path.getsize(full_path),
                        "modified": datetime.fromtimestamp(
                            os.path.getmtime(full_path)
                        ).strftime("%Y-%m-%d %H:%M:%S")
                    })

            return files

        except Exception as e:
            return [{"error": str(e)}]

    @staticmethod
    def write_file(filepath: str, content: str):
        """
        Write content into file.
        """

        try:

            directory = os.path.dirname(filepath)

            if directory:
                os.makedirs(directory, exist_ok=True)

            with open(filepath, "w", encoding="utf-8") as f:
                f.write(content)

            return {
                "success": True,
                "message": "File written successfully."
            }

        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }

    @staticmethod
    def search_in_file(filepath: str, keyword: str):
        """
        Search keyword inside file.
        """

        result = FileTools.read_file(filepath)

        if not result["success"]:
            return result

        text = result["content"]

        keyword_lower = keyword.lower()

        text_lower = text.lower()

        matches = []

        start = 0

        while True:

            index = text_lower.find(keyword_lower, start)

            if index == -1:
                break

            context_start = max(0, index - 40)
            context_end = min(len(text), index + len(keyword) + 40)

            matches.append({
                "position": index,
                "context": text[context_start:context_end]
            })

            start = index + len(keyword)

        return {
            "success": True,
            "keyword": keyword,
            "count": len(matches),
            "matches": matches
        }