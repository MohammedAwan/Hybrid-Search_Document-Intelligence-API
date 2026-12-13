This tutorial walks us through the basics of RAG

Usual Data pipeline-  Loading --> Chunking --> Embedding --> Storage --> Retrieval

## Topics Covered:-

### 1.Document Loaders-

Langchain supports various document types such as excel, pdf, text etc.

Refer [docs.langchain.com/oss/python/integrations/document_loaders](https://docs.langchain.com/oss/python/integrations/document_loaders)

### 2.Text splitters

- splits the text into smaller parts, makes it efficient for further processing.
- ex: RecursiveCharacterSplitter( comonly used ), CharacterSplitter()

Refer [docs.langchain.com/oss/python/integrations/splitters/index](https://docs.langchain.com/oss/python/integrations/splitters/index)

### 3.Embedding Models

- Converts text into numbers called embeddings.
- We are using jina embedding models for this project as it offers a generous free tier.

### 4. Vector Databases

- stores embeddings such that they carry semantic meanings
- we use local vector DB called FAISS for this project
- VECTORs can be stored in 3 ways:
- 1) In-memory- Stored temporarily in runtime
  2) In persistant memory- Stored in a file(ROM)
  3) Cloud- Some cloud DB

### 5.
