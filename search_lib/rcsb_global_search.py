import requests
import base64

def download_pdb(pdb_id, save_path=None):
    """
    Downloads a PDB file from the RCSB PDB site.

    Parameters:
    pdb_id (str): The ID of the PDB file to download.
    save_path (str): The path to save the downloaded PDB file. If None, saves in the current directory.
    """
    url = f"https://files.rcsb.org/download/{pdb_id}.pdb"
    response = requests.get(url)
    if response.status_code == 200:
        # file_name = f"{pdb_id}.pdb"
        # if save_path:
        #     file_name = f"{save_path}/{file_name}"
        # with open(file_name, 'wb') as file:
        #     file.write(response.content)
        # # print(f"PDB file {pdb_id} downloaded successfully.")
        return base64.b64encode(response.content).decode("utf-8") # sending encoded data
    else:
        # print(f"Failed to download PDB file {pdb_id}. Status code: {response.status_code}")
        return False
    

if __name__ == "__main__":
    print(download_pdb("1MBO"))