states = ('Rainy', 'Sunny')
observations = ('walk', 'shop', 'clean') 
start_p = {'Rainy': 0.6, 'Sunny': 0.4} 
trans_p = {
'Rainy': {'Rainy': 0.7, 'Sunny': 0.3},
'Sunny': {'Rainy': 0.4, 'Sunny': 0.6}
}
emit_p = {
'Rainy': {'walk': 0.1, 'shop': 0.4, 'clean': 0.5},
'Sunny': {'walk': 0.6, 'shop': 0.3, 'clean': 0.1}
}
def viterbi(obs): V = [{}]
path = {}


for s in states:
    V[0][s] = start_p[s] * emit_p[s][obs[0]] 
    path[s] = [s]
    for t in range(1, len(obs)): 
        V.append({})
        new_path = {} 
    for s in states:
        (prob, prev) = max((V[t-1][s0] * trans_p[s0][s] * emit_p[s][obs[t]], s0) for s0 in states)
        V[t][s] = prob
        new_path[s] = path[prev] + [s]
        path = new_path
        (prob, final_state) = max((V[-1][s], s) for s in states) 
        return prob, path[final_state]


prob, best = viterbi(['walk', 'shop', 'clean']) 
print("Best Path:", best)   