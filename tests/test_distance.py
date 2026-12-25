from src.cleaner import calculate_distance
atom1=(0,0,0)
atom2=(3,4,0)
distance= calculate_distance(atom1,atom2)
print("distance:", distance)


from src.cleaner import calculate_distances
zn = [0, 0, 0]
protein_atoms = [
    [3, 4, 0],
    [0, 0, 5],
    [1, 2, 2]
]
distances = calculate_distances(zn, protein_atoms)
print(distances)