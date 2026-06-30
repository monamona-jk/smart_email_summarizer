from nltk.tokenize import sent_tokenize

# Read email
with open("sample_email.txt", "r") as file:
    email = file.read()

# Split into sentences
sentences = sent_tokenize(email)

# Display first two sentences as summary
summary = " ".join(sentences[:2])

print("Original Email:\n")
print(email)

print("\nSummary:\n")
print(summary)