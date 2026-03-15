from transformers import AutoTokenizer, AutoModelForSequenceClassification
import torch

def get_model():
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    
    tokenizer = AutoTokenizer.from_pretrained("/home/alpaco/project_2/RK/code/original/best_model")
    model = AutoModelForSequenceClassification.from_pretrained("/home/alpaco/project_2/RK/code/original/best_model")
    model.to(device)
    
    return tokenizer, model, device
