import requests
HF_API_KEY=

def classify_text(text):
    API_URL="https://router.huggingface.co/hf-inference/models/distilbert/distilbert-base-uncased-finetuned-sst-2-english"
    headers={"Authorization":f"Bearer {HF_API_KEY}"}
    payload={"inputs":text}
    response=requests.post(API_URL,headers=headers,json=payload)
    return response.json()

if __name__=="__main__":
    userinput=input("Enter text")
    result=classify_text(userinput)
    print(result)