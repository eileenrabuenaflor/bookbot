def get_book_text(file):
    with open(file) as f:
        content = f.read()
    return content
        

def get_num_words(text):

    num_words = text.split()
    return len(num_words)


def get_num_chars(text):
    count = {}
    for i in range(len(text)):
        if not text[i].isalpha():
            continue
        c = text[i].lower()
        if c not in count:
            count[c] = 0
        count[c] += 1
    return count

def sort_chars(chars):
    return sorted(chars.items(), key=lambda x: x[1], reverse=True)
        