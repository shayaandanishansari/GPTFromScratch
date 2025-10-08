# 1 Load Data
raw_data = open('dataset.txt', 'r').read()

# 2 Tokenise
characters = sorted(list(set(raw_data)))

stoi = {char: i for i, char in enumerate(characters)}
itos = {i: char for i, char in enumerate(characters)}

# 3 Encode
encoded_data = [stoi[c] for c in raw_data]

# 4 Training Validation Split
n = int(len(raw_data) * 0.9)
training_data = encoded_data[:n]
validation_data = encoded_data[n:]


