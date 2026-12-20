import tiktoken


texts = [
    "What is the syllabus?",
    "What is the syllabus for Data Structures in BE IT third semester?",
    "What is the sylabus?",
    "WHAT IS THE SYLLABUS?",
]
enc = tiktoken.get_encoding("cl100k_base")

for text in texts:
    ids = enc.encode(text)
    print("Text:", text)
    print("Token IDs:", len(ids))