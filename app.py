import streamlit as st
from src.fetcher import download_pdb
from src.discovery import search_pdb_table

st.set_page_config(
    page_title="PDB Pocket Extractor",
    page_icon="🧬",
    layout="wide"
)

st.title("🧬 PDB Pocket Extractor")

st.write(
    "Analyse protein structures and identify "
    "ligand-binding pocket residues."
)

st.subheader("1. Discover Protein Structures")

keyword = st.text_input(
    "Search by biological keyword",
    placeholder="e.g. breast cancer, zebrafish, insulin"
)

if st.button("Search PDB Database"):

    if not keyword.strip():
        st.warning("Please enter a search keyword.")

    else:
        try:
            with st.spinner("Searching RCSB PDB database..."):

                results = search_pdb_table(keyword, rows=10)

            if results.empty:
                st.info("No matching structures found.")

            else:
                st.success(f"Found {len(results)} structures.")
                st.dataframe(
                    results,
                    use_container_width=True,
                    hide_index=True
                )

        except Exception as e:
            st.error(f"Search failed: {e}")

st.subheader("1. Select Protein Structure")

pdb_id = st.text_input(
    "Enter PDB ID",
    placeholder="e.g. 1CA2, 4HHB, 6LU7",
    max_chars=4
).strip().upper()

ligand_name = st.text_input(
    "Enter Ligand Name",
    value="ZN",
    max_chars=3
).strip().upper()

radius = st.number_input(
    "Pocket Search Radius (Å)",
    min_value=0.1,
    max_value=20.0,
    value=5.0,
    step=0.5
)

if pdb_id:
    st.write(f"Selected PDB ID: {pdb_id}")

if st.button("Download PDB Structure"):

    if len(pdb_id) != 4:
        st.error("Please enter a valid 4-character PDB ID.")

    else:
        try:
            with st.spinner("Downloading protein structure..."):
                pdb_file = download_pdb(pdb_id)

            st.success(f"Successfully downloaded {pdb_id}!")
            st.write("File location:", str(pdb_file))

        except Exception as e:
            st.error(f"Download failed: {e}")