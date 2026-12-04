# Computational Drug Discovery

**Tasnim Ansari | Pharmacy and Bioinformatics & Computational Biology**

## Undergraduate research background

My undergraduate research at North South University investigated potential PIM-2 kinase inhibitors through computer-aided drug design. The methods documented in my academic CV include SWISS-MODEL protein homology modeling, CASTp binding-pocket characterization, LEA3D ligand design, molecular docking and in silico ADME profiling.

The original thesis and primary results were not available for verification when this repository was created. No unpublished ligand structures, docking scores, thesis text or collaborative data are reproduced here. The description is based on the documented research background, not a reconstruction of experimental findings.

## Independent educational experiment: molecular descriptors

This newly written Python workflow uses RDKit to calculate molecular weight, estimated logP, hydrogen-bond donor and acceptor counts, topological polar surface area, rotatable bonds, molecular formula and Lipinski rule-of-five violation counts for six illustrative small molecules.

The example panel consists of familiar molecular structures, not PIM-2 inhibitors selected by the thesis or by a docking experiment. Descriptor calculation demonstrates basic cheminformatics and drug-likeness screening. It does not predict binding affinity, kinase selectivity, efficacy, safety, brain penetration or clinical pharmacokinetics. Rule-of-five thresholds are heuristics, not acceptance criteria for a therapeutic candidate.

### Reproduce

Python 3.12.

```bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python src/descriptors.py --input examples/molecules.csv --out results
```

Outputs: descriptors.csv, a molecular structure grid and RDKit version information. Six automated tests check known formulas and descriptors, equivalent SMILES, invalid input, rule-of-five logic and output generation. Results are pending execution verification.

## Future independent research

A comparative study of PIM-2 and PIM-3 is a proposed direction, not completed work. Before proceeding, establish reference structure and assay provenance, select a scientifically justified benchmark, define validation criteria and distinguish computational predictions from measured activity. No docking runs or target-specific inhibitor predictions have been performed in this repository.

## References

- [RDKit Python documentation](https://www.rdkit.org/docs/GettingStartedInPython.html)
- [RDKit release 2024.9.6](https://pypi.org/project/rdkit/2024.9.6/)
- [SWISS-MODEL](https://swissmodel.expasy.org/)
- [CASTp](https://sts.bioe.uic.edu/castp/)
- [Academic portfolio](https://venusqueen.github.io/projects.html#academic-projects)
