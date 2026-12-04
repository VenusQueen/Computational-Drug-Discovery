"""Compute molecular descriptors for an illustrative small-molecule panel."""
import argparse
import csv
from pathlib import Path
from rdkit import Chem, rdBase
from rdkit.Chem import Descriptors, Lipinski, rdMolDescriptors, Draw

def describe(smiles):
    mol=Chem.MolFromSmiles(smiles)
    if mol is None or mol.GetNumAtoms()==0 or len(Chem.GetMolFrags(mol))!=1:
        raise ValueError("Expected a valid single-component molecule")
    mw=Descriptors.MolWt(mol)
    logp=Descriptors.MolLogP(mol)
    hbd=Lipinski.NumHDonors(mol)
    hba=Lipinski.NumHAcceptors(mol)
    return dict(canonical_smiles=Chem.MolToSmiles(mol),formula=rdMolDescriptors.CalcMolFormula(mol),
                molecular_weight=mw,logp=logp,hbd=hbd,hba=hba,
                tpsa=Descriptors.TPSA(mol),rotatable_bonds=Lipinski.NumRotatableBonds(mol),
                rule_of_five_violations=sum((mw>500,logp>5,hbd>5,hba>10)))

def run(source,out):
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    with open(source,newline="") as f: entries=list(csv.DictReader(f))
    if not entries: raise ValueError("Empty molecule panel")
    if len({r["name"] for r in entries})!=len(entries): raise ValueError("Duplicate names")
    rows=[dict(name=r["name"],**describe(r["smiles"])) for r in entries]
    with (out/"descriptors.csv").open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    img=Draw.MolsToGridImage([Chem.MolFromSmiles(r["canonical_smiles"]) for r in rows],
                            legends=[r["name"] for r in rows],molsPerRow=3,subImgSize=(240,200))
    img.save(out/"molecule_panel.png")
    (out/"version.txt").write_text(rdBase.rdkitVersion+"\n")
    for r in rows: print(r)
    return rows

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input",default="examples/molecules.csv")
    p.add_argument("--out",default="results")
    a=p.parse_args();run(a.input,a.out)
