import joblib
import re
import numpy as np
import pandas as pd
from scipy.sparse import hstack, csr_matrix
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from textblob import TextBlob

EMOTION_MAP = {
    0: "neutral",   1: "anger",   2: "disgust",
    3: "fear",      4: "happiness", 5: "sadness", 6: "surprise"
}

class EmotionPredictor:

    def __init__(self, model_dir="emotion_model"):
        self.vec_word  = joblib.load(f"{model_dir}/vec_word.pkl")
        self.vec_char  = joblib.load(f"{model_dir}/vec_char.pkl")
        self.vec_ctx   = joblib.load(f"{model_dir}/vec_ctx.pkl")
        self.act_enc   = joblib.load(f"{model_dir}/act_enc.pkl")
        self.prev_enc  = joblib.load(f"{model_dir}/prev_enc.pkl")
        self.scaler    = joblib.load(f"{model_dir}/scaler.pkl")
        self.selector  = joblib.load(f"{model_dir}/selector.pkl")
        self.svc       = joblib.load(f"{model_dir}/svc.pkl")
        self.vader     = SentimentIntensityAnalyzer()

    def _clean(self, text):
        text = text.lower()
        text = re.sub(r'\s+',         ' ',   text)
        text = re.sub(r'\s([?.!,])',  r'\1', text)
        text = re.sub(r"[^a-zA-Z?.!, ]+", "", text)
        return text.strip()

    def _num_features(self, sentences):
        rows = []
        for s in sentences:
            v  = self.vader.polarity_scores(s)
            tb = TextBlob(s).sentiment
            rows.append([
                v["neg"], v["neu"], v["pos"], v["compound"],
                tb.polarity, tb.subjectivity,
                len(s), len(s.split()),
                s.count("!"), s.count("?")
            ])
        cols = [
            "vader_neg","vader_neu","vader_pos","vader_compound",
            "tb_polarity","tb_subjectivity",
            "length","word_count","exclamation","question"
        ]
        return pd.DataFrame(rows, columns=cols)


    def predict(self, feedbacks: list[dict]) -> list[dict]:
        """
        feedbacks: list of dicts with keys:
            - "sentence"     : str  — the feedback text (required)
            - "context"      : str  — previous utterance, "" if none (optional)
            - "act"          : int  — dialogue act 1-4 (optional, default 1)
            - "prev_emotion" : int  — previous emotion 0-6 (optional, default 0)

        returns: same list with "emotion_id" and "emotion" added to each dict
        """

        for f in feedbacks:
            f.setdefault("context",      "")
            f.setdefault("act",          1)
            f.setdefault("prev_emotion", 0)

        sentences = [self._clean(f["sentence"]) for f in feedbacks]
        contexts  = [self._clean(f["context"])  for f in feedbacks]
        acts      = [[f["act"]]          for f in feedbacks]
        prev_emos = [[f["prev_emotion"]] for f in feedbacks]

        X_word = self.vec_word.transform(sentences)
        X_char = self.vec_char.transform(sentences)
        X_ctx  = self.vec_ctx.transform(contexts)
        X_act  = self.act_enc.transform(pd.DataFrame(acts,      columns=["act"]))
        X_prev = self.prev_enc.transform(pd.DataFrame(prev_emos, columns=["prev_emotion"]))

        num_df  = self._num_features(sentences)
        X_num   = csr_matrix(self.scaler.transform(num_df))

        X = hstack([X_word, X_char, X_ctx, X_act, X_num, X_prev])
        X = self.selector.transform(X)

        preds = self.svc.predict(X)

        for f, pred in zip(feedbacks, preds):
            f["emotion_id"] = int(pred)
            f["emotion"]    = EMOTION_MAP[int(pred)]

        return feedbacks

    def summarise(self, feedbacks: list[dict]) -> dict:
        """
        Call after predict(). Returns:
            - counts     : {emotion_label: count}
            - percentages: {emotion_label: pct}
            - dominant   : the most common emotion
        """
        from collections import Counter
        counts = Counter(f["emotion"] for f in feedbacks)
        total  = len(feedbacks)
        return {
            "counts":      dict(counts),
            "percentages": {k: round(v / total * 100, 1)
                            for k, v in counts.items()},
            "dominant":    counts.most_common(1)[0][0],
            "total":       total
        }
    

import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, "emotion_model")

predictor = EmotionPredictor(MODEL_PATH)


def predict_single(text):
    result = predictor.predict([{"sentence": text}])
    return result[0]["emotion"]