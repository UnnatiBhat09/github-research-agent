def search_files(files, keyword):
    matches = []

    for f in files:
        if keyword.lower() in f["path"].lower():
            matches.append(f["path"])

    return matches