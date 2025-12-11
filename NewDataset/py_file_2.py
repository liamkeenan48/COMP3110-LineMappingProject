def read_lines(path):
    # Print non-empty lines in the file
    with open(path) as f:
        for line in f:
            text = line.strip()
            if text:
                print(text)
