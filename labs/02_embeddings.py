from sentence_transformers import SentenceTransformer
import numpy as np


def similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))


model = SentenceTransformer("all-MiniLM-L6-v2")

question = "What topics are in Data Structures?"
good     = "Course content: Unit 1 covers Arrays and Linked Lists."
bad      = "The last date for exam fee payment is 20 March."

question_vec = model.encode(question)
good_vec = model.encode(good)
bad_vec = model.encode(bad)

print("question vs good:", similarity(question_vec, good_vec))
print("question vs bad :", similarity(question_vec, bad_vec))