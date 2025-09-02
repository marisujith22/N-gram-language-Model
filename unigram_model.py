"""import pandas as pd

def count_ngrams(text, n):
    tokens = text.lower().split()
    ngram_counts = {}

    if n <= 0:
        return {}
    if len(tokens) < n:
        return {} 

    for i in range(len(tokens) - n + 1):
        ngram = tuple(tokens[i : i + n])

     
     
        ngram_counts[ngram] = ngram_counts.get(ngram ,0) + 1

   # for x, y in ngram_counts.items(text, n):



        #unigram_probabilities = {tokens: count/ ngram_counts for tokens, count in unigram_counts.items()}


    return ngram_counts

   




text = "The Internet has dramatically changed the way we communicate, learn, and do business. From emails to social media platforms, the ability to instantly share information across the globe has transformed societies. Educational resources have become more accessible than ever before, allowing students from remote areas to access world-class learning materials. Similarly, e-commerce has enabled small businesses to reach international markets without the need for physical stores. However, this digital revolution also brings challenges such as privacy concerns, cybercrime, and digital addiction. As the Internet continues to evolve, it is essential for individuals and governments to work together to ensure it remains a force for good."

unigram_counts = count_ngrams(text, 1)
bigram_counts = count_ngrams(text, 2)
df = pd.DataFrame.from_dict(unigram_counts, orient='index', columns=['Count'])
df.index.name = 'Unigram'
print(df)
df = pd.DataFrame.from_dict(bigram_counts, orient='index', columns=['Count'])
df.index.name = 'Bigram'
print(df)"""

def count_ngrams(text, n):
    tokens = text.lower().split()
    ngram_counts = {}

    if n <= 0:
        return {}
    if len(tokens) < n:
        return {} 

    for i in range(len(tokens) - n + 1):
        ngram = tuple(tokens[i : i + n])
        ngram_counts[ngram] = ngram_counts.get(ngram ,0) + 1


    return ngram_counts

def ngram_probability(ngram_counts, ngram):
    n = len(ngram)
    if n <= 0 or ngram not in ngram_counts:
        return 0.0

    total_count = sum(ngram_counts.values())
    return ngram_counts[ngram] / total_count if total_count > 0 else 0.0
def calculate_ngram_probabilities(ngram_counts):
    total_count = sum(ngram_counts.values())
    if total_count == 0:
        return {}
    return {ngram: count / total_count for ngram, count in ngram_counts.items()}
#def probability(ngram_counts, ngram):
    #n = len(ngram)
    #if n <= 0 or ngram not in ngram_counts:
        #return 0.0

#total_count = sum(ngram_counts.values())
#ngram_counts[ngram] / total_count if total_count > 0 else 0.0
text = "The Internet has dramatically changed the way we communicate, learn, and do business. From emails to social media platforms, the ability to instantly share information across the globe has transformed societies. Educational resources have become more accessible than ever before, allowing students from remote areas to access world-class learning materials. Similarly, e-commerce has enabled small businesses to reach international markets without the need for physical stores. However, this digital revolution also brings challenges such as privacy concerns, cybercrime, and digital addiction. As the Internet continues to evolve, it is essential for individuals and governments to work together to ensure it remains a force for good."

unigram_counts = count_ngrams(text, 1)
bigram_counts = count_ngrams(text, 2)

unigram_probabilities = calculate_ngram_probabilities(unigram_counts)
bigram_probabilities = calculate_ngram_probabilities(bigram_counts)

print("\nUnigram Probabilities:")
for unigram, prob in unigram_probabilities.items():
    print(f"{unigram}: {prob:.4f}")

print("\nBigram Probabilities:")
for bigram, prob in bigram_probabilities.items():
    print(f"{bigram}: {prob:.4f}")

print("Unigram Counts:")
for unigram, count in unigram_counts.items():
    print(f"{unigram}: {count}")

print("\nBigram Counts:")
for bigram, count in bigram_counts.items():
    print(f"{bigram}: {count}")




  


    



    


