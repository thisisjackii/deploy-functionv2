import spacy
import json
import logging

nlp_ner = spacy.load("models/model-best")

def index(request):
    request_json = request.get_json()
    if request.args and 'message' in request.args:
        text = request.args.get('message')
    elif request_json and 'message' in request_json:
        text = request.get_json()['message']
    else:
        text = "Tanaman konyal dapat tumbuh dengan baik di dataran tinggi dan berproduksi setelah berumur kurang lebih 1 tahun."
    return encode_result(text, processText(text))

def encode_result(text, result, encoding='json'):
    return json.dumps([{'text': text, 'ner': result}])

def processText(mytext):
    global nlp_ner
    doc = nlp_ner(mytext)
    d = []
    if len(doc.ents) > 0:
        for ent in doc.ents:
            d.append({
                "start": ent.start_char,
                "end": ent.end_char,
                "label": ent.label_,
                "text": ent.text,
            })
    return d