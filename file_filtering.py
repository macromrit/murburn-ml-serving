import os
import glob

def get_filenames_with_pattern(folder_path, pattern="*.pdb"):
  """
  Gets filenames from a folder path matching a specific pattern.

  Args:
      folder_path (str): Path to the folder.
      pattern (str, optional): Pattern to match filenames (default: "*").

  Returns:
      list: List of filenames matching the pattern in the folder.
  """

  # Use glob.glob to find files with the pattern
  filenames = glob.glob(os.path.join(folder_path, pattern))
  return filenames

# # Example usage (get all .pdb files)
# folder_path = "pdb_only_murzymes"  # folder's path
# filenames = get_filenames_with_pattern(folder_path, pattern="*.pdb")


# print(len(filenames))

# print("Filenames matching *.pdb:")


# for filename in filenames:
#   with (
#     open(filename, "rb") as jammer, 
#     open("pdb_only_murzymes" + filename.strip("murzymes"), "wb") as hammer, 
#   ):
#     hammer.write(jammer.read())


# for filename in filenames:
#   with (
#     open(filename, "rb") as jammer, 
#     open("pdb_only_non_murzymes" + filename.strip("non_murzymes"), "wb") as hammer, 
#   ):
#     hammer.write(jammer.read())
