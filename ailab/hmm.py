import numpy as np
from hmmlearn import hmm

# States and observations
states = ["Motivated", "Not Motivated"]
n_states = len(states)

observations = ["Study", "Procrastinate", "Sleep"]
n_observations = len(observations)

# Transition probabilities
transition_probs = np.array([
    [0.7, 0.3],   # Motivated -> Motivated / Not Motivated
    [0.4, 0.6]    # Not Motivated -> Motivated / Not Motivated
])

# Emission probabilities
emission_probs = np.array([
    [0.6, 0.3, 0.1],  # Motivated -> Study / Procrastinate / Sleep
    [0.2, 0.5, 0.3]   # Not Motivated -> Study / Procrastinate / Sleep
])

# Starting probabilities
start_probs = np.array([0.5, 0.5])

# Define the model
model = hmm.CategoricalHMM(n_components=n_states, init_params="")
model.startprob_ = start_probs
model.transmat_ = transition_probs
model.emissionprob_ = emission_probs

# Observation sequence: [Procrastinate, Study, Sleep]
obs_seq = np.array([[1], [0], [2]])

# Run Viterbi algorithm
logprob, hidden_states = model.decode(obs_seq, algorithm="viterbi")

print("Observed sequence:", [observations[i[0]] for i in obs_seq])
print("Predicted hidden states:", [states[i] for i in hidden_states])
print("Log likelihood of sequence:", logprob)

if hidden_states[-1] == 1:
    print("Decision: Student needs motivation session!")
else:
    print("Decision: Student is on track.")
