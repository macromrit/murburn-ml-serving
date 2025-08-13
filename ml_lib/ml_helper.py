import os
import pickle as pkl
from sentence_transformers import SentenceTransformer

# HF Model id -> sentence-transformers/all-MiniLM-L6-v2
embeddings_model = SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')

def inpEncoder(inp: str):
    return [[float(ftr) for ftr in embeddings_model.encode(inp)]]

with open('ml_lib/pdb_svm_classifier.pkl', 'rb') as jammer:
    classification_model = pkl.load(jammer)

def classificationWrapper(inp: str):
    return classification_model.predict(inpEncoder(inp))[0]

if __name__ == "__main__":
    # 1 -> murzyme file
    # 0 -> non-murzyme file
    print(classificationWrapper("hello world"))