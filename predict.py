import pickle
import numpy as np

model = pickle.load(open("model/icu_model.pkl", "rb"))

def predict_risk(hr, spo2, rr, temp, bp):
    data = np.array([[hr, spo2, rr, temp, bp]])
    prob = model.predict_proba(data)[0][1]
    return prob