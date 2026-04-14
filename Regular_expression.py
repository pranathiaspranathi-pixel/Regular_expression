import re

def multi_re_find(patterns, phrase):
    '''
    Takes in a list of regex patterns
    Prints a list of all matches
    '''
    for pattern in patterns:
        print('Searching the phrase using the re check: %r' % pattern)
        print(re.findall(pattern, phrase))
        print('\n')


test_phrase = 'This is a string with numbers 12334555 and symbol #'

test_pattern = [
    r'\d+',  # sequence of digits
    r'\D+',  # sequence of non-digits
    r'\s+',  # sequence of whitespace
    r'\S+',  # sequence of non-whitespace
    r'\w+',  # alphanumeric characters
    r'\W+',  # non-alphanumeric
]

print(multi_re_find(test_pattern, test_phrase))