"""Reference exercise, not a connector or an ERP test."""
def submit(book, key, qty):
    if key not in book:
        book[key] = qty
        return 'posted'
    return 'same' if book[key] == qty else 'hold'

if __name__ == '__main__':
    book = {}
    for qty, verdict in [(12, 'posted'), (12, 'same'), (14, 'hold')]:
        assert submit(book, 'AL-41', qty) == verdict
        assert book == {'AL-41': 12}
    print('3 decisions; 3 independent checks of document count and quantity')
