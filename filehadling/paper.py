rows = 6
for i in range(rows):
    if i == rows - 1:
        print('*' * (rows + 4))  # Last row is all stars
    else:
        print('*' + ' ' * i + '*')  # Stars with increasing space between
