from hmmlearn import hmm 
import numpy as np

model = hmm.MultinomialHMM(n_components=2) 
model.startprob_ = np.array([0.6, 0.4]) 
model.transmat_ = np.array([[0.7, 0.3],[0.4, 0.6]])
model.emissionprob_ = np.array([[0.5, 0.5],[0.1, 0.9]])
obs = np.array([[0, 1, 0]]).T
logprob, states = model.decode(obs) 
print("Hidden States:", states)
