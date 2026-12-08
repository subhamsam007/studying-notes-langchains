from langchain_community.document_loaders import TextLoader # from langchain.document_loaders import TextLoader for loading text files
data = TextLoader(r"C:\Users\Subham\Desktop\gen ai\New folder\rag project practice\document\notes.txt") # path to the text file
docs = data.load() # load the documents
print(f"Content of the first document: \n {docs[0].page_content}") # print the content of the first document