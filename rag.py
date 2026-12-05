from pypdf import PdfReader
from langchain_core.documents import Document

def read_pdf_file(file_name):
    reader = PdfReader(file_name)
    
    docs = []
    for index, page in enumerate(reader.pages):
        doc = Document(
            page_content = page.extract_text(),
            metadata = {'source': file_name, 'page': index + 1}
        )
        docs.append(doc)
        
    return docs
        
        

def main():
    docs = read_pdf_file('symptoms.pdf')
    print(len(docs))
    print(docs[0])

if __name__ == '__main__':
    main()
    