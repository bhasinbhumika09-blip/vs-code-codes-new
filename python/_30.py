with open("python/_31.txt") as f:
    content = f.read()
    if ("twinkel" in content):
        print("the word twimkel is present in the file")

    else:
        print("the word twimkel is not present in the file")