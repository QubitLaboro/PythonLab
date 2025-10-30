# First codespace script
lemma="Hello CodeWorld"
partial=str()

for i in lemma:
    partial+=i
    print(partial)
for i in range(1,len(lemma)):
    print(partial[:-i])