from supabase import create_client, Client

SUPABASE_URL = "https://ucipqjzpoaovpjjnopfb.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InVjaXBxanpwb2FvdnBqam5vcGZiIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NzU1MjA5NzAsImV4cCI6MjA5MTA5Njk3MH0.TNCNd2fcCFxCCzvu2rPVtsEXmZIeZvHDH3z9L_7lz1I"

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

questions = [
    {
        "question_id": "EAMCET_CHEM_016",
        "actual_question": "The hybridization of carbon in diamond is",
        "options": ["1) sp", "2) sp²", "3) sp³", "4) sp³d"],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "Chemical Bonding: Hybridization",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_017",
        "actual_question": "The bond angle in a water molecule is approximately",
        "options": ["1) 90°", "2) 104.5°", "3) 109.5°", "4) 120°"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Chemical Bonding: VSEPR Theory",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_018",
        "actual_question": "Among the following, the molecule with the highest dipole moment is",
        "options": ["1) CO₂", "2) BF₃", "3) NF₃", "4) NH₃"],
        "correct_answer": 4,
        "subject": "Chemistry",
        "topic": "Chemical Bonding: Dipole Moment",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_019",
        "actual_question": "The number of sigma and pi bonds in CH₂=CH-CH=CH₂ are respectively",
        "options": ["1) 9σ, 2π", "2) 7σ, 2π", "3) 9σ, 1π", "4) 8σ, 2π"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Chemical Bonding: Sigma and Pi Bonds",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_020",
        "actual_question": "According to the molecular orbital theory, the bond order of O₂ is",
        "options": ["1) 1", "2) 2", "3) 3", "4) 1.5"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Chemical Bonding: Molecular Orbital Theory",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_021",
        "actual_question": "The species that is paramagnetic is",
        "options": ["1) N₂", "2) O₂", "3) F₂", "4) C₂"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Chemical Bonding: Molecular Orbital Theory",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_CHEM_022",
        "actual_question": "The shape of XeF₄ is",
        "options": ["1) Tetrahedral", "2) Square planar", "3) See-saw", "4) Octahedral"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Chemical Bonding: Noble Gas Compounds",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_CHEM_023",
        "actual_question": "The Haber process for the manufacture of ammonia uses a catalyst of",
        "options": ["1) Vanadium pentoxide", "2) Iron with molybdenum", "3) Platinum", "4) Nickel"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Chemical Equilibrium: Industrial Applications",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_024",
        "actual_question": "For the reaction N₂ + 3H₂ ⇌ 2NH₃, if Kp = 0.05 atm⁻² at 400°C, the relationship between Kp and Kc is given by Kp = Kc(RT)^Δn where Δn equals",
        "options": ["1) -2", "2) 2", "3) -1", "4) 1"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Chemical Equilibrium: Kp and Kc Relation",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_CHEM_025",
        "actual_question": "The pH of a 0.001 M HCl solution is",
        "options": ["1) 1", "2) 2", "3) 3", "4) 4"],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "Ionic Equilibrium: pH",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_026",
        "actual_question": "The buffer solution is prepared by mixing",
        "options": ["1) Strong acid + Strong base", "2) Weak acid + Its conjugate base", "3) Strong acid + Weak base", "4) Two strong acids"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Ionic Equilibrium: Buffer Solutions",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_027",
        "actual_question": "The solubility product of AgCl is 1.6 × 10⁻¹⁰. The solubility of AgCl in mol/L is",
        "options": ["1) 1.26 × 10⁻⁵", "2) 1.6 × 10⁻¹⁰", "3) 4 × 10⁻⁵", "4) 1.6 × 10⁻⁵"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Ionic Equilibrium: Solubility Product",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_CHEM_028",
        "actual_question": "The conjugate base of H₂PO₄⁻ is",
        "options": ["1) H₃PO₄", "2) HPO₄²⁻", "3) PO₄³⁻", "4) H₂PO₄⁻"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Ionic Equilibrium: Conjugate Acid-Base Pairs",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_029",
        "actual_question": "The enthalpy of combustion of methane is -890 kJ/mol. The enthalpy of formation of CO₂ is -394 kJ/mol and that of H₂O is -286 kJ/mol. The enthalpy of formation of methane is",
        "options": ["1) -76 kJ/mol", "2) +76 kJ/mol", "3) -210 kJ/mol", "4) +210 kJ/mol"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Thermodynamics: Hess's Law",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_CHEM_030",
        "actual_question": "For a spontaneous process at constant temperature and pressure",
        "options": ["1) ΔG > 0", "2) ΔG < 0", "3) ΔG = 0", "4) ΔH > 0"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Thermodynamics: Gibbs Free Energy",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_031",
        "actual_question": "The entropy change for the fusion of 1 mol of ice at 0°C (ΔH_fusion = 6 kJ/mol) is",
        "options": ["1) 22 J/K/mol", "2) 6000 J/K/mol", "3) 6 J/K/mol", "4) 220 J/K/mol"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Thermodynamics: Entropy",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_032",
        "actual_question": "The standard electrode potential of Zn²⁺/Zn is -0.76 V and Cu²⁺/Cu is +0.34 V. The EMF of a Daniell cell is",
        "options": ["1) 0.42 V", "2) 1.10 V", "3) -1.10 V", "4) -0.42 V"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Electrochemistry: EMF of Cell",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_033",
        "actual_question": "During the electrolysis of molten NaCl, the product at cathode is",
        "options": ["1) Chlorine", "2) Sodium", "3) Sodium hydroxide", "4) Hydrogen"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Electrochemistry: Electrolysis",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_034",
        "actual_question": "The molar conductivity of a solution increases with dilution because",
        "options": ["1) More ions are produced", "2) Ion-ion interactions decrease", "3) More solvent is added", "4) Ions move faster"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Electrochemistry: Molar Conductivity",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_035",
        "actual_question": "The number of Faradays required to deposit 1 mole of aluminium from Al³⁺ is",
        "options": ["1) 1", "2) 2", "3) 3", "4) 6"],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "Electrochemistry: Faraday's Laws",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_036",
        "actual_question": "For a first order reaction with rate constant k = 0.0693 min⁻¹, the half-life is",
        "options": ["1) 5 min", "2) 10 min", "3) 15 min", "4) 20 min"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Chemical Kinetics: First Order Reactions",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_037",
        "actual_question": "For a reaction, the activation energy is 60 kJ/mol and the enthalpy change is -20 kJ/mol. The activation energy for the reverse reaction is",
        "options": ["1) 40 kJ/mol", "2) 60 kJ/mol", "3) 80 kJ/mol", "4) 20 kJ/mol"],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "Chemical Kinetics: Activation Energy",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_CHEM_038",
        "actual_question": "The rate of a reaction doubles when the temperature increases from 300 K to 310 K. The activation energy of the reaction is approximately (R = 8.314 J/mol⋅K)",
        "options": ["1) 53.6 kJ/mol", "2) 26.8 kJ/mol", "3) 107.2 kJ/mol", "4) 13.4 kJ/mol"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Chemical Kinetics: Arrhenius Equation",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_CHEM_039",
        "actual_question": "The unit of rate constant for a second order reaction is",
        "options": ["1) s⁻¹", "2) mol⁻¹ L s⁻¹", "3) mol L⁻¹ s⁻¹", "4) mol⁻² L² s⁻¹"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Chemical Kinetics: Order of Reaction",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_040",
        "actual_question": "The colligative property that is used to determine molecular mass of polymers is",
        "options": ["1) Elevation of boiling point", "2) Depression of freezing point", "3) Osmotic pressure", "4) Relative lowering of vapour pressure"],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "Solutions: Colligative Properties",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_041",
        "actual_question": "The van't Hoff factor for 0.1 M BaCl₂ solution (assuming complete dissociation) is",
        "options": ["1) 1", "2) 2", "3) 3", "4) 4"],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "Solutions: van't Hoff Factor",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_042",
        "actual_question": "The boiling point elevation of a solution containing 3 g of a non-volatile solute in 100 g of water is 0.52°C. If Kb = 0.52 K⋅kg/mol, the molar mass of the solute is",
        "options": ["1) 30 g/mol", "2) 60 g/mol", "3) 90 g/mol", "4) 120 g/mol"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Solutions: Boiling Point Elevation",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_CHEM_043",
        "actual_question": "Henry's law constant KH for a gas increases with temperature. This means that the solubility of the gas in liquid",
        "options": ["1) Increases with temperature", "2) Decreases with temperature", "3) Remains unchanged", "4) First increases then decreases"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Solutions: Henry's Law",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_044",
        "actual_question": "Which of the following is an example of a lyophilic colloid?",
        "options": ["1) Gold sol", "2) Starch solution", "3) As₂S₃ sol", "4) Fe(OH)₃ sol"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Surface Chemistry: Colloids",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_045",
        "actual_question": "The phenomenon of scattering of light by colloidal particles is called",
        "options": ["1) Electrophoresis", "2) Brownian motion", "3) Tyndall effect", "4) Dialysis"],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "Surface Chemistry: Tyndall Effect",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_046",
        "actual_question": "Physical adsorption is characterized by",
        "options": ["1) High activation energy", "2) Irreversibility", "3) Van der Waals forces", "4) Chemical bond formation"],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "Surface Chemistry: Adsorption",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_047",
        "actual_question": "The element with the electronic configuration [Xe] 4f¹⁴ 5d¹ 6s² belongs to",
        "options": ["1) s-block", "2) p-block", "3) d-block", "4) f-block"],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "Periodic Table: Electronic Configuration",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_CHEM_048",
        "actual_question": "Among the halogens, the one with the highest electron affinity is",
        "options": ["1) Fluorine", "2) Chlorine", "3) Bromine", "4) Iodine"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Periodic Table: Electron Affinity",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_CHEM_049",
        "actual_question": "The ionization energy of elements generally increases across a period because",
        "options": ["1) Atomic radius increases", "2) Nuclear charge increases with same shielding", "3) Electron affinity decreases", "4) Number of shells increases"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Periodic Table: Ionization Energy",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_050",
        "actual_question": "The element with the smallest atomic radius among the following is",
        "options": ["1) Na", "2) Mg", "3) Al", "4) Cl"],
        "correct_answer": 4,
        "subject": "Chemistry",
        "topic": "Periodic Table: Atomic Radius",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_051",
        "actual_question": "The quantum numbers for the 19th electron in potassium (K, Z=19) are",
        "options": ["1) n=3, l=2, ml=0, ms=+1/2", "2) n=4, l=0, ml=0, ms=+1/2", "3) n=3, l=1, ml=0, ms=+1/2", "4) n=4, l=1, ml=0, ms=+1/2"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Atomic Structure: Quantum Numbers",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_CHEM_052",
        "actual_question": "The maximum number of electrons that can be accommodated in a subshell with l = 3 is",
        "options": ["1) 6", "2) 10", "3) 14", "4) 18"],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "Atomic Structure: Electronic Configuration",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_053",
        "actual_question": "The de Broglie wavelength of an electron with kinetic energy E is proportional to",
        "options": ["1) √E", "2) 1/√E", "3) E", "4) 1/E"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Atomic Structure: Wave-Particle Duality",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_054",
        "actual_question": "The number of radial nodes for a 3p orbital is",
        "options": ["1) 0", "2) 1", "3) 2", "4) 3"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Atomic Structure: Nodes in Orbitals",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_CHEM_055",
        "actual_question": "The oxidation state of Mn in KMnO₄ is",
        "options": ["1) +4", "2) +5", "3) +6", "4) +7"],
        "correct_answer": 4,
        "subject": "Chemistry",
        "topic": "Redox Reactions: Oxidation States",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_056",
        "actual_question": "In the reaction: 2KMnO₄ + 3H₂SO₄ + 5H₂C₂O₄ → K₂SO₄ + 2MnSO₄ + 10CO₂ + 8H₂O, the equivalent weight of KMnO₄ is (molecular weight = 158)",
        "options": ["1) 158", "2) 79", "3) 31.6", "4) 52.67"],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "Redox Reactions: Equivalent Weight",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_CHEM_057",
        "actual_question": "The number of moles of electrons required to reduce 1 mole of Cr₂O₇²⁻ to Cr³⁺ is",
        "options": ["1) 3", "2) 6", "3) 2", "4) 7"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Redox Reactions: Balancing Equations",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_CHEM_058",
        "actual_question": "The IUPAC name of CH₃-CH(OH)-CH₂-CHO is",
        "options": ["1) 3-Hydroxybutanal", "2) 2-Hydroxybutanal", "3) 4-Hydroxybutanal", "4) 3-Hydroxybutan-1-al"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Organic Chemistry: IUPAC Nomenclature",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_059",
        "actual_question": "The correct order of acidity of the following is: (I) Ethanol (II) Phenol (III) Acetic acid (IV) Water",
        "options": ["1) III > II > IV > I", "2) III > II > I > IV", "3) II > III > I > IV", "4) I > II > III > IV"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Organic Chemistry: Acidity Comparison",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_CHEM_060",
        "actual_question": "The major product of dehydration of 2-butanol in the presence of concentrated H₂SO₄ is",
        "options": ["1) 1-Butene", "2) 2-Butene", "3) 1,3-Butadiene", "4) Isobutylene"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Organic Chemistry: Elimination Reactions",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_061",
        "actual_question": "In Friedel-Crafts alkylation of benzene with CH₃Cl, the catalyst used is",
        "options": ["1) FeCl₃", "2) AlCl₃", "3) ZnCl₂", "4) CuCl₂"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Organic Chemistry: Electrophilic Aromatic Substitution",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_062",
        "actual_question": "Markovnikov's rule is applicable to the addition of HBr to",
        "options": ["1) Ethene", "2) Propene", "3) Ethyne", "4) Methane"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Organic Chemistry: Markovnikov's Rule",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_063",
        "actual_question": "The Grignard reagent CH₃MgBr on reaction with formaldehyde followed by hydrolysis gives",
        "options": ["1) Methanol", "2) Ethanol", "3) Propanol", "4) Acetaldehyde"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Organic Chemistry: Grignard Reagent",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_064",
        "actual_question": "The product obtained by the reaction of acetaldehyde with HCN followed by hydrolysis is",
        "options": ["1) Lactic acid", "2) Acetic acid", "3) Oxalic acid", "4) Glycolic acid"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Organic Chemistry: Aldol and Cyanohydrin Reactions",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_CHEM_065",
        "actual_question": "The reagent used to distinguish between acetaldehyde and acetone is",
        "options": ["1) NaOH", "2) Fehling's solution", "3) HCl", "4) Na₂CO₃"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Organic Chemistry: Distinction Tests",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_066",
        "actual_question": "Cannizzaro reaction is given by aldehydes that",
        "options": ["1) Have α-hydrogen", "2) Do not have α-hydrogen", "3) Are aromatic only", "4) Are aliphatic only"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Organic Chemistry: Cannizzaro Reaction",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_067",
        "actual_question": "The product of the reaction of aniline with bromine water is",
        "options": ["1) o-Bromoaniline", "2) p-Bromoaniline", "3) 2,4-Dibromoaniline", "4) 2,4,6-Tribromoaniline"],
        "correct_answer": 4,
        "subject": "Chemistry",
        "topic": "Organic Chemistry: Amines",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_068",
        "actual_question": "The basicity order of amines in aqueous solution is",
        "options": ["1) NH₃ > CH₃NH₂ > (CH₃)₂NH", "2) (CH₃)₂NH > CH₃NH₂ > NH₃", "3) (CH₃)₃N > (CH₃)₂NH > CH₃NH₂", "4) CH₃NH₂ > (CH₃)₂NH > (CH₃)₃N"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Organic Chemistry: Basicity of Amines",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_CHEM_069",
        "actual_question": "In the Sandmeyer reaction, benzenediazonium chloride is treated with CuCN/KCN to give",
        "options": ["1) Chlorobenzene", "2) Bromobenzene", "3) Benzonitrile", "4) Phenol"],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "Organic Chemistry: Diazonium Reactions",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_070",
        "actual_question": "The type of isomerism exhibited by [Co(NH₃)₅Br]SO₄ and [Co(NH₃)₅SO₄]Br is",
        "options": ["1) Geometrical isomerism", "2) Optical isomerism", "3) Ionization isomerism", "4) Linkage isomerism"],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "Coordination Compounds: Isomerism",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_071",
        "actual_question": "The coordination number of Co in [Co(en)₂Cl₂]⁺ is",
        "options": ["1) 2", "2) 4", "3) 6", "4) 8"],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "Coordination Compounds: Coordination Number",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_072",
        "actual_question": "According to crystal field theory, the colour of [Ti(H₂O)₆]³⁺ is due to",
        "options": ["1) Charge transfer", "2) d-d transition", "3) s-p transition", "4) Ligand absorption"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Coordination Compounds: Crystal Field Theory",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_073",
        "actual_question": "The IUPAC name of [Pt(NH₃)₂Cl₂] is",
        "options": ["1) Diamminedichloroplatinum(II)", "2) Dichlorodiammineplatinum(II)", "3) Platinum diamine dichloride", "4) Diammineplatinum(II) dichloride"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Coordination Compounds: IUPAC Nomenclature",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_074",
        "actual_question": "The magnetic moment of [Fe(CN)₆]⁴⁻ is 0 BM. The hybridization of Fe²⁺ in this complex is",
        "options": ["1) sp³d²", "2) d²sp³", "3) sp³", "4) dsp²"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Coordination Compounds: Hybridization",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_CHEM_075",
        "actual_question": "The ore from which aluminium is extracted is",
        "options": ["1) Haematite", "2) Bauxite", "3) Galena", "4) Calamine"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Metallurgy: Extraction of Metals",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_076",
        "actual_question": "In the thermite process, the reducing agent is",
        "options": ["1) Carbon", "2) Coke", "3) Aluminium powder", "4) Hydrogen"],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "Metallurgy: Thermite Process",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_077",
        "actual_question": "The d-block element with the highest melting point is",
        "options": ["1) Iron", "2) Chromium", "3) Tungsten", "4) Platinum"],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "d-Block Elements: Physical Properties",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_078",
        "actual_question": "The oxidation state of chromium in potassium dichromate (K₂Cr₂O₇) is",
        "options": ["1) +3", "2) +4", "3) +6", "4) +7"],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "d-Block Elements: Oxidation States",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_079",
        "actual_question": "Lanthanide contraction is due to",
        "options": ["1) Poor shielding of 4f electrons", "2) Expansion of 5d orbitals", "3) Increase in nuclear charge only", "4) Decrease in number of electrons"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "f-Block Elements: Lanthanide Contraction",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_080",
        "actual_question": "Which of the following is an interhalogen compound?",
        "options": ["1) IF₇", "2) HF", "3) NaCl", "4) PCl₅"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "p-Block Elements: Interhalogen Compounds",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_081",
        "actual_question": "The allotrope of phosphorus that is most reactive is",
        "options": ["1) White phosphorus", "2) Red phosphorus", "3) Black phosphorus", "4) Violet phosphorus"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "p-Block Elements: Phosphorus Allotropes",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_082",
        "actual_question": "The structure of H₂SO₄ molecule contains",
        "options": ["1) 2 S-OH bonds and 2 S=O bonds", "2) 4 S-OH bonds", "3) 4 S=O bonds", "4) 1 S-OH bond and 3 S=O bonds"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "p-Block Elements: Oxoacids of Sulphur",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_CHEM_083",
        "actual_question": "The gas released when copper reacts with dilute HNO₃ is",
        "options": ["1) NO₂", "2) NO", "3) N₂O", "4) N₂"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "p-Block Elements: Nitrogen Compounds",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_084",
        "actual_question": "The number of P-O-P bonds in cyclic metaphosphoric acid (HPO₃)₃ is",
        "options": ["1) 0", "2) 2", "3) 3", "4) 6"],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "p-Block Elements: Phosphorus Oxoacids",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_CHEM_085",
        "actual_question": "The geometry of SO₃ molecule is",
        "options": ["1) Pyramidal", "2) Tetrahedral", "3) Trigonal planar", "4) Bent"],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "p-Block Elements: Structure of Oxides",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_086",
        "actual_question": "The type of reaction involved in the conversion of glucose to ethanol by yeast is",
        "options": ["1) Oxidation", "2) Reduction", "3) Fermentation", "4) Hydrolysis"],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "Biomolecules: Carbohydrates",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_087",
        "actual_question": "The amino acid that is optically inactive is",
        "options": ["1) Alanine", "2) Glycine", "3) Valine", "4) Leucine"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Biomolecules: Amino Acids",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_088",
        "actual_question": "DNA and RNA differ in that",
        "options": ["1) DNA has uracil, RNA has thymine", "2) DNA has deoxyribose, RNA has ribose", "3) DNA is single stranded, RNA is double stranded", "4) DNA has ribose, RNA has deoxyribose"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Biomolecules: Nucleic Acids",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_089",
        "actual_question": "The secondary structure of proteins is stabilized by",
        "options": ["1) Peptide bonds", "2) Hydrogen bonds", "3) Disulphide bonds", "4) Ionic bonds"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Biomolecules: Protein Structure",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_090",
        "actual_question": "Nylon-6,6 is a polymer of",
        "options": ["1) Caprolactam", "2) Adipic acid and hexamethylenediamine", "3) Ethylene glycol and terephthalic acid", "4) Styrene"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Polymers: Condensation Polymers",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_091",
        "actual_question": "Natural rubber is a polymer of",
        "options": ["1) Chloroprene", "2) Isoprene", "3) Butadiene", "4) Styrene"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Polymers: Natural Polymers",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_092",
        "actual_question": "Bakelite is a thermosetting polymer prepared from phenol and",
        "options": ["1) Acetaldehyde", "2) Formaldehyde", "3) Benzaldehyde", "4) Acetone"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Polymers: Thermosetting Polymers",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_093",
        "actual_question": "The monomer used in the preparation of Teflon is",
        "options": ["1) Ethylene", "2) Vinyl chloride", "3) Tetrafluoroethylene", "4) Acrylonitrile"],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "Polymers: Addition Polymers",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_094",
        "actual_question": "An antiseptic is a chemical substance that",
        "options": ["1) Kills bacteria in the body", "2) Prevents infection on living tissues", "3) Cures disease", "4) Acts as a pain killer"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Chemistry in Everyday Life: Drugs",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_095",
        "actual_question": "Aspirin is chemically",
        "options": ["1) Methyl salicylate", "2) Acetyl salicylic acid", "3) Benzoic acid", "4) Salicylic acid"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Chemistry in Everyday Life: Medicines",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_096",
        "actual_question": "The Wurtz reaction involves the reaction of an alkyl halide with",
        "options": ["1) Zinc dust", "2) Sodium metal in dry ether", "3) Magnesium in dry ether", "4) Lithium in THF"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Organic Chemistry: Wurtz Reaction",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_097",
        "actual_question": "In SN1 reaction, the rate of reaction depends on the concentration of",
        "options": ["1) Both substrate and nucleophile", "2) Substrate only", "3) Nucleophile only", "4) Solvent"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Organic Chemistry: SN1 and SN2 Reactions",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_098",
        "actual_question": "The product of Kolbe's reaction (reaction of sodium phenoxide with CO₂ followed by acidification) is",
        "options": ["1) Benzoic acid", "2) Salicylic acid", "3) Phenyl acetate", "4) Anisole"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Organic Chemistry: Kolbe's Reaction",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_099",
        "actual_question": "Among the following carbonyl compounds, the one that undergoes aldol condensation is",
        "options": ["1) HCHO", "2) C₆H₅CHO", "3) CH₃CHO", "4) (CH₃)₃CCHO"],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "Organic Chemistry: Aldol Condensation",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_CHEM_100",
        "actual_question": "The Williamson ether synthesis involves the reaction of",
        "options": ["1) Alcohol + HCl", "2) Alkoxide + Alkyl halide", "3) Aldehyde + Alcohol", "4) Ketone + Alcohol"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Organic Chemistry: Williamson Synthesis",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_101",
        "actual_question": "Clemmensen reduction of a ketone is carried out with",
        "options": ["1) Zn-Hg/conc. HCl", "2) LiAlH₄", "3) NaBH₄", "4) H₂/Pd"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Organic Chemistry: Reduction Reactions",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_102",
        "actual_question": "Ozonolysis of benzene gives",
        "options": ["1) Formaldehyde", "2) Glyoxal", "3) Acetaldehyde", "4) Benzaldehyde"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Organic Chemistry: Ozonolysis",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_CHEM_103",
        "actual_question": "The reagent used for the conversion of an acid to an acid chloride is",
        "options": ["1) HCl", "2) Cl₂", "3) SOCl₂", "4) NaCl"],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "Organic Chemistry: Acyl Chlorides",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_104",
        "actual_question": "The reaction of a carboxylic acid with an alcohol in the presence of an acid catalyst is called",
        "options": ["1) Saponification", "2) Esterification", "3) Hydrolysis", "4) Fermentation"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Organic Chemistry: Esterification",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_105",
        "actual_question": "Lucas test is used to distinguish between",
        "options": ["1) Aldehydes and ketones", "2) Primary, secondary and tertiary alcohols", "3) Alkenes and alkynes", "4) Acids and bases"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Organic Chemistry: Distinction Tests",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_106",
        "actual_question": "The compound that gives a positive iodoform test is",
        "options": ["1) Methanol", "2) Ethanol", "3) Dimethyl ether", "4) Diethyl ether"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Organic Chemistry: Iodoform Test",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_107",
        "actual_question": "The Hofmann bromamide reaction converts",
        "options": ["1) Amide to amine with one less carbon", "2) Amine to amide", "3) Amine to nitrile", "4) Nitrile to amine"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Organic Chemistry: Hofmann Rearrangement",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_CHEM_108",
        "actual_question": "The inert gas used in filling fluorescent tubes is",
        "options": ["1) Helium", "2) Neon", "3) Argon", "4) Krypton"],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "s-Block Elements: Noble Gas Applications",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_109",
        "actual_question": "Plaster of Paris is chemically",
        "options": ["1) CaSO₄·2H₂O", "2) CaSO₄·½H₂O", "3) CaSO₄", "4) 2CaSO₄·H₂O"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "s-Block Elements: Calcium Compounds",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_110",
        "actual_question": "The anomalous behavior of lithium compared to other alkali metals is due to",
        "options": ["1) Large atomic size", "2) Small size and high charge density", "3) Low ionization energy", "4) High electron affinity"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "s-Block Elements: Diagonal Relationship",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_111",
        "actual_question": "The molecular formula of a compound with 40% C, 6.7% H, and 53.3% O and molar mass of 180 g/mol is",
        "options": ["1) C₃H₆O₃", "2) C₆H₁₂O₆", "3) CH₂O", "4) C₂H₄O₂"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Basic Concepts: Molecular Formula",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_CHEM_112",
        "actual_question": "The number of moles of CO₂ produced on complete combustion of 1 mole of glucose (C₆H₁₂O₆) is",
        "options": ["1) 3", "2) 6", "3) 12", "4) 1"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Basic Concepts: Stoichiometry",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_113",
        "actual_question": "At STP, 22.4 L of a gas has a mass of 44 g. The gas is",
        "options": ["1) O₂", "2) N₂", "3) CO₂", "4) SO₂"],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "States of Matter: Molar Volume",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_114",
        "actual_question": "According to the kinetic molecular theory, the average kinetic energy of gas molecules is directly proportional to",
        "options": ["1) Pressure", "2) Volume", "3) Absolute temperature", "4) Molar mass"],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "States of Matter: Kinetic Theory of Gases",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_115",
        "actual_question": "The van der Waals constant 'b' is a measure of",
        "options": ["1) Intermolecular attraction", "2) Volume occupied by gas molecules", "3) Compressibility", "4) Ideal behavior"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "States of Matter: Real Gases",
        "difficulty_tag": "Medium"
    },
]

def upload():
    print(f"Uploading {len(questions)} Chemistry questions...")
    success = 0
    failed = 0
    for q in questions:
        try:
            supabase.from_("golden_questions").upsert(q, on_conflict="question_id").execute()
            print(f"  ✓ {q['question_id']} — {q['topic']} ({q['difficulty_tag']})")
            success += 1
        except Exception as e:
            print(f"  ✗ {q['question_id']} FAILED: {e}")
            failed += 1

    print(f"\nDone: {success} uploaded, {failed} failed.")
    diff_counts = {}
    for q in questions:
        d = q['difficulty_tag']
        diff_counts[d] = diff_counts.get(d, 0) + 1
    print(f"Difficulty breakdown: {diff_counts}")

if __name__ == "__main__":
    upload()
