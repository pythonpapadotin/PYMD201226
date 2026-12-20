# create a function find_if_all_alphabets_are_present(sentence)
# which will return
# True or False based on the sentence passed

sentence1 = 'the quick brown fox jumps over a lazy dog'

sentence2 = 'the red fox'

sentence3 = 'the quick brown fox jumps over a lazy dog 3'

sentence4 = "@#$@%@$ sdfjklsdf 234234"

sentence5 = "@#$@%@$ sdfjklsdf 234234 the quick brown " \
            "fox jumps over a lazy dog"


def find_if_all_alphabets_are_present(sentence):
    alphabets = set()
    for char in sentence:
        if char.isalpha():
            alphabets.add(char)
    return len(alphabets) == 26


assert find_if_all_alphabets_are_present(sentence1) is True

assert find_if_all_alphabets_are_present(sentence2) is False

assert find_if_all_alphabets_are_present(sentence3) is True

assert find_if_all_alphabets_are_present(sentence4) is False

assert find_if_all_alphabets_are_present(sentence5) is True

