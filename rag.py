from pypdf import PdfReader
from langchain_core.documents import Document
from openai import OpenAI
import dotenv

dotenv.load_dotenv()


def read_pdf_file(file_name):
    docs = []
    reader = PdfReader(file_name)
    for index, page in enumerate(reader.pages):
        doc = Document(page_content=page.extract_text() or '', metadata={
                       'source': file_name, 'pageNo': index+1})
        docs.append(doc)
    return docs


def main():
    docs = read_pdf_file('symptoms.pdf')
    print(docs[0])


if __name__ == '__main__':
    main()
