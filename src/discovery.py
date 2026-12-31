import requests
import pandas as pd

def search_pdb(keyword, rows=10):

    url = "https://search.rcsb.org/rcsbsearch/v2/query"

    query = {
        "query": {
            "type": "terminal",
            "service": "full_text",
            "parameters": {
                "value": keyword
            }
        },
        "return_type": "entry",
        "request_options": {
            "paginate": {
                "start": 0,
                "rows": rows
            }
        }
    }

    response = requests.post(
        url,
        json=query,
        timeout=30
    )

    response.raise_for_status()

    data = response.json()

    return [
        item["identifier"]
        for item in data.get("result_set", [])
    ]

def get_pdb_details(pdb_id):

    url = (
        f"https://data.rcsb.org/rest/v1/core/entry/{pdb_id.upper()}"
    )

    response = requests.get(url, timeout=30)
    response.raise_for_status()

    data = response.json()

    return {
        "pdb_id": pdb_id.upper(),
        "title": data.get(
            "struct", {}
        ).get("title", "Not available"),

        "method": data.get(
            "exptl", [{}]
        )[0].get("method", "Not available"),

        "organism": get_pdb_organism(pdb_id)
    }

def get_pdb_organism(pdb_id):

    url = (
        f"https://data.rcsb.org/rest/v1/core/polymer_entity/"
        f"{pdb_id.upper()}/1"
    )

    response = requests.get(url, timeout=30)
    response.raise_for_status()

    data = response.json()

    return data.get(
        "rcsb_entity_source_organism", [{}]
    )[0].get(
        "scientific_name", "Not available"
    )
def get_pdb_ligands(pdb_id):

    url = "https://data.rcsb.org/graphql"

    query = f"""
    {{
        entry(entry_id: "{pdb_id.upper()}") {{
            nonpolymer_entities {{
                nonpolymer_comp {{
                    chem_comp {{
                        id
                        name
                    }}
                }}
            }}
        }}
    }}
    """

    response = requests.post(
        url,
        json={"query": query},
        timeout=30
    )

    response.raise_for_status()

    data = response.json()

    entities = (
        data.get("data", {})
        .get("entry", {})
        or {}
    ).get("nonpolymer_entities") or []

    ligands = []

    for entity in entities:
        component = entity.get("nonpolymer_comp") or {}
        chemical = component.get("chem_comp") or {}

        ligand_id = chemical.get("id")
        ligand_name = chemical.get("name")

        if ligand_id:
            ligands.append(
                f"{ligand_id} - {ligand_name or 'Unknown'}"
            )

    return sorted(set(ligands))

def search_pdb_table(keyword, rows=10):

    pdb_ids = search_pdb(keyword, rows)

    results = []

    for pdb_id in pdb_ids:
        try:
            details = get_pdb_details(pdb_id)

            details["ligands"] = ", ".join(
                get_pdb_ligands(pdb_id)
            ) or "None reported"

            results.append(details)

        except Exception as e:
            print(f"Could not retrieve {pdb_id}: {e}")

    return pd.DataFrame(results)