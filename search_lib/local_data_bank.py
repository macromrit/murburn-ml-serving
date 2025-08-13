import json
import base64


with open("search_lib/title-pdb-file-murzyme-mapping.json", 'r') as jammer:
    # file_path: [TITLE, PDBID, murzyme]
    murzyme_files = json.loads(jammer.read())

with open("search_lib/title-pdb-file-non-murzyme-mapping.json", 'r') as hammer:
    # file_path: [TITLE, PDBID, non-murzyme]
    non_murzyme_files = json.loads(hammer.read())

def searchForThisFile(search_keywd: str):
    search_keywd = search_keywd.strip().casefold()
    results = list()

    for k, v in murzyme_files.items():
        if search_keywd in v[0].casefold() or search_keywd in v[1].casefold() or search_keywd in v[2].casefold():
            results.append((k, v)) # ( filepath, [TITLE, PDBID, non-murzyme] )

    for k, v in non_murzyme_files.items():
        if search_keywd in v[0].casefold() or search_keywd in v[1].casefold() or search_keywd in v[2].casefold():
            results.append((k, v)) # ( filepath, [TITLE, PDBID, non-murzyme] )

    return results

def downloadFileContentInb64(file_path):
    with open(file_path, 'rb') as jammer:
        return base64.b64encode(jammer.read()).decode("utf-8") # sending encoded data

if __name__ == "__main__":
    # print(len(murzyme_files))
    # print(len(non_murzyme_files))
    # print(len(searchForThisFile("")))
    pass

