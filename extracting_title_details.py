from file_filtering import get_filenames_with_pattern
import json


file_data_dict = {} # {(file_title, pdbid, murzyme/non-murzyme): file_path}

file_paths = get_filenames_with_pattern('pdb_only_non_murzymes', '*.pdb')
print(len(file_paths))
for f in file_paths:
    with open(f, 'r') as jammer:
        data = jammer.readlines()
        TITLE = ""
        for i in data:
            if 'TITLE' in i:
                TITLE = ' '.join(i.split()[1:]).strip()
                break
        file_data_dict[f] = (TITLE, f.strip("pdb_only_non_murzymes/").strip(".pdb"), "non-murzyme")

with open("title-pdb-file-non-murzyme-mapping.json", 'w') as hammer:
    hammer.write(json.dumps(file_data_dict))