from Bio.PDB import PDBList
#create the downloader
pdb1=PDBList()

#download str 1CA2
file_path= pdb1.retrieve_pdb_file("ICA2", pdir="input", file_format="pdb")
print("Downloaded file:", file_path)