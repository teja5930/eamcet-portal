from supabase import create_client, Client

SUPABASE_URL = "https://ucipqjzpoaovpjjnopfb.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InVjaXBxanpwb2FvdnBqam5vcGZiIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NzU1MjA5NzAsImV4cCI6MjA5MTA5Njk3MH0.TNCNd2fcCFxCCzvu2rPVtsEXmZIeZvHDH3z9L_7lz1I"

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

questions = [
    # ============================================================
    # PHYSICS — More PYQs (2015–2024) — Batch 2
    # ============================================================

    # --- Fluid Mechanics ---
    {
        "question_id": "EAMCET_PHY_156",
        "actual_question": "[AP EAMCET 2023] A body floats in water with 2/3 of its volume above the surface. The density of the body is",
        "options": ["1) 333 kg/m³", "2) 500 kg/m³", "3) 667 kg/m³", "4) 1000 kg/m³"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Fluids: Archimedes' Principle",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_157",
        "actual_question": "[TS EAMCET 2022] Water flows through a horizontal pipe of varying cross-section. At a point where the speed is 2 m/s, the pressure is 2 × 10⁵ Pa. At another point where the speed is 4 m/s, the pressure is (density of water = 1000 kg/m³)",
        "options": ["1) 1.94 × 10⁵ Pa", "2) 1.8 × 10⁵ Pa", "3) 2.06 × 10⁵ Pa", "4) 2.2 × 10⁵ Pa"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Fluids: Bernoulli's Theorem",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_158",
        "actual_question": "[AP EAMCET 2019] The excess pressure inside a soap bubble of radius 0.01 m is (surface tension of soap solution = 0.03 N/m)",
        "options": ["1) 6 Pa", "2) 12 Pa", "3) 3 Pa", "4) 24 Pa"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Fluids: Excess Pressure in Soap Bubble",
        "difficulty_tag": "Medium"
    },

    # --- Heat Transfer ---
    {
        "question_id": "EAMCET_PHY_159",
        "actual_question": "[TS EAMCET 2021] Two rods of same length and area of cross-section have thermal conductivities K₁ and K₂. If they are connected in series, the effective thermal conductivity is",
        "options": ["1) K₁ + K₂", "2) K₁K₂/(K₁+K₂)", "3) 2K₁K₂/(K₁+K₂)", "4) (K₁+K₂)/2"],
        "correct_answer": 3,
        "subject": "Physics",
        "topic": "Heat Transfer: Conductivity in Series",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_160",
        "actual_question": "[AP EAMCET 2018] A black body at 1000 K radiates maximum energy at wavelength λ. If its temperature is raised to 2000 K, the maximum energy will be radiated at wavelength",
        "options": ["1) λ/2", "2) 2λ", "3) λ/4", "4) 4λ"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Heat Transfer: Wien's Displacement Law",
        "difficulty_tag": "Medium"
    },

    # --- Units & Dimensions ---
    {
        "question_id": "EAMCET_PHY_161",
        "actual_question": "[TS EAMCET 2024] The dimensions of Planck's constant are the same as that of",
        "options": ["1) Energy", "2) Power", "3) Angular momentum", "4) Force"],
        "correct_answer": 3,
        "subject": "Physics",
        "topic": "Units & Dimensions: Dimensional Analysis",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_162",
        "actual_question": "[AP EAMCET 2017] If E, M, J and G denote energy, mass, angular momentum and gravitational constant respectively, then the dimensions of EJ²/(M⁵G²) are",
        "options": ["1) [M⁰L⁰T⁰]", "2) [MLT⁻²]", "3) [M²L³T⁻²]", "4) [ML²T⁻¹]"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Units & Dimensions: Dimensional Verification",
        "difficulty_tag": "Difficult"
    },

    # --- Properties of Solids ---
    {
        "question_id": "EAMCET_PHY_163",
        "actual_question": "[TS EAMCET 2020] A wire of length L and radius r is loaded with a weight M. If Young's modulus of the wire is Y, the extension produced is",
        "options": ["1) MgL/(πr²Y)", "2) Mg/(πrLY)", "3) MgLr/(πY)", "4) πr²Y/(MgL)"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Elasticity: Young's Modulus Extension",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_164",
        "actual_question": "[AP EAMCET 2016] The ratio of radii of two wires of same material is 2:1. If they are stretched by the same force, the ratio of their stresses is",
        "options": ["1) 1:4", "2) 4:1", "3) 1:2", "4) 2:1"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Elasticity: Stress Comparison",
        "difficulty_tag": "Medium"
    },

    # --- Kinetic Theory ---
    {
        "question_id": "EAMCET_PHY_165",
        "actual_question": "[TS EAMCET 2023] The rms speed of hydrogen molecules at 300 K is v. The rms speed of oxygen molecules at 1200 K is",
        "options": ["1) v/2", "2) v", "3) 2v", "4) v/4"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Kinetic Theory: RMS Speed",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_166",
        "actual_question": "[AP EAMCET 2015] The mean free path of a gas molecule depends on",
        "options": ["1) Temperature only", "2) Pressure only", "3) Both temperature and pressure", "4) Neither"],
        "correct_answer": 3,
        "subject": "Physics",
        "topic": "Kinetic Theory: Mean Free Path",
        "difficulty_tag": "Medium"
    },

    # --- Ray Optics ---
    {
        "question_id": "EAMCET_PHY_167",
        "actual_question": "[TS EAMCET 2022] An object is placed 30 cm from a convex mirror of focal length 20 cm. The image is formed at",
        "options": ["1) 12 cm behind mirror", "2) 60 cm behind mirror", "3) 12 cm in front of mirror", "4) 60 cm in front of mirror"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Ray Optics: Convex Mirror",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_168",
        "actual_question": "[AP EAMCET 2021] Total internal reflection occurs when light travels from",
        "options": ["1) Rarer to denser medium", "2) Denser to rarer medium when angle > critical angle", "3) Any medium at any angle", "4) Denser to rarer medium at any angle"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Ray Optics: Total Internal Reflection",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_169",
        "actual_question": "[TS EAMCET 2019] The power of a convex lens of focal length 25 cm is",
        "options": ["1) +2.5 D", "2) +4 D", "3) −4 D", "4) +0.25 D"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Ray Optics: Lens Power",
        "difficulty_tag": "Medium"
    },

    # --- Semiconductors ---
    {
        "question_id": "EAMCET_PHY_170",
        "actual_question": "[AP EAMCET 2024] In an NPN transistor, the current gain β = 100. If the base current is 50 μA, the collector current is",
        "options": ["1) 5 mA", "2) 0.5 mA", "3) 50 mA", "4) 500 μA"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Semiconductor Devices: Transistor Current Gain",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_171",
        "actual_question": "[TS EAMCET 2020] The output of a NAND gate when both inputs are 1 is",
        "options": ["1) 0", "2) 1", "3) Undefined", "4) Depends on gate"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Semiconductor Devices: Logic Gates",
        "difficulty_tag": "Medium"
    },

    # --- Communication Systems ---
    {
        "question_id": "EAMCET_PHY_172",
        "actual_question": "[AP EAMCET 2023] In amplitude modulation, the bandwidth is equal to",
        "options": ["1) Carrier frequency", "2) Modulating frequency", "3) Twice the modulating frequency", "4) Half the carrier frequency"],
        "correct_answer": 3,
        "subject": "Physics",
        "topic": "Communication Systems: AM Bandwidth",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_173",
        "actual_question": "[TS EAMCET 2018] The range of ground wave propagation is limited due to",
        "options": ["1) Curvature of Earth", "2) Ionosphere", "3) Troposphere", "4) Solar radiation"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Communication Systems: Ground Wave",
        "difficulty_tag": "Medium"
    },

    # --- Photoelectric Effect ---
    {
        "question_id": "EAMCET_PHY_174",
        "actual_question": "[AP EAMCET 2022] The work function of a metal is 4 eV. The threshold wavelength for photoelectric emission is approximately (h = 6.6 × 10⁻³⁴ J⋅s, c = 3 × 10⁸ m/s)",
        "options": ["1) 310 nm", "2) 620 nm", "3) 155 nm", "4) 1240 nm"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Photoelectric Effect: Threshold Wavelength",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_175",
        "actual_question": "[TS EAMCET 2017] The stopping potential for photoelectrons emitted from a surface illuminated by light of wavelength λ₁ is V₁. When the wavelength is changed to λ₂ (< λ₁), the stopping potential changes to V₂. Then",
        "options": ["1) V₂ > V₁", "2) V₂ < V₁", "3) V₂ = V₁", "4) Cannot be determined"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Photoelectric Effect: Stopping Potential",
        "difficulty_tag": "Medium"
    },

    # ============================================================
    # CHEMISTRY — More PYQs (2015–2024) — Batch 2
    # ============================================================

    # --- Solutions ---
    {
        "question_id": "EAMCET_CHEM_146",
        "actual_question": "[TS EAMCET 2024] The elevation in boiling point of a solution of 1.8 g glucose (M = 180) in 100 g water is (Kb = 0.52 K⋅kg/mol)",
        "options": ["1) 0.052 K", "2) 0.52 K", "3) 5.2 K", "4) 0.0052 K"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Solutions: Boiling Point Elevation",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_147",
        "actual_question": "[AP EAMCET 2023] The van't Hoff factor for a strong electrolyte NaCl in dilute solution is approximately",
        "options": ["1) 1", "2) 2", "3) 3", "4) 0.5"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Solutions: van't Hoff Factor",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_148",
        "actual_question": "[TS EAMCET 2021] Raoult's law is obeyed by",
        "options": ["1) Ideal solutions", "2) Non-ideal solutions", "3) Electrolyte solutions", "4) Colloidal solutions"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Solutions: Raoult's Law",
        "difficulty_tag": "Medium"
    },

    # --- Surface Chemistry ---
    {
        "question_id": "EAMCET_CHEM_149",
        "actual_question": "[AP EAMCET 2022] The coagulation of As₂S₃ sol is most effectively brought about by",
        "options": ["1) NaCl", "2) BaCl₂", "3) AlCl₃", "4) KCl"],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "Surface Chemistry: Coagulation (Hardy-Schulze)",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_CHEM_150",
        "actual_question": "[TS EAMCET 2020] Which of the following is an example of chemisorption?",
        "options": ["1) Gas adsorbed on charcoal", "2) O₂ adsorbed on tungsten", "3) N₂ adsorbed on mica", "4) Water vapour on silica gel"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Surface Chemistry: Chemisorption",
        "difficulty_tag": "Medium"
    },

    # --- Solid State ---
    {
        "question_id": "EAMCET_CHEM_151",
        "actual_question": "[AP EAMCET 2024] The number of atoms present in the unit cell of BCC structure is",
        "options": ["1) 1", "2) 2", "3) 4", "4) 6"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Solid State: BCC Unit Cell",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_152",
        "actual_question": "[TS EAMCET 2019] In NaCl crystal, each Na⁺ ion is surrounded by how many Cl⁻ ions?",
        "options": ["1) 4", "2) 6", "3) 8", "4) 12"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Solid State: Coordination Number",
        "difficulty_tag": "Medium"
    },

    # --- Amines ---
    {
        "question_id": "EAMCET_CHEM_153",
        "actual_question": "[AP EAMCET 2023] The correct order of basicity among aliphatic amines in aqueous solution is",
        "options": ["1) 1° > 2° > 3°", "2) 2° > 1° > 3°", "3) 3° > 2° > 1°", "4) 2° > 3° > 1°"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Amines: Basicity Order",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_CHEM_154",
        "actual_question": "[TS EAMCET 2022] The reagent used in Hinsberg test to distinguish between primary, secondary, and tertiary amines is",
        "options": ["1) Nitrous acid", "2) Benzenesulfonyl chloride", "3) Carbylamine", "4) Acetyl chloride"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Amines: Hinsberg Test",
        "difficulty_tag": "Medium"
    },

    # --- Carbohydrates & Biomolecules ---
    {
        "question_id": "EAMCET_CHEM_155",
        "actual_question": "[AP EAMCET 2021] Sucrose on hydrolysis gives",
        "options": ["1) Glucose + Glucose", "2) Glucose + Fructose", "3) Fructose + Fructose", "4) Glucose + Galactose"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Biomolecules: Sucrose Hydrolysis",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_156",
        "actual_question": "[TS EAMCET 2020] The secondary structure of proteins is stabilized by",
        "options": ["1) Peptide bonds", "2) Hydrogen bonds", "3) Disulphide bridges", "4) Ionic bonds"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Biomolecules: Protein Structure",
        "difficulty_tag": "Medium"
    },

    # --- Polymers ---
    {
        "question_id": "EAMCET_CHEM_157",
        "actual_question": "[AP EAMCET 2024] Nylon 6,6 is a polymer of",
        "options": ["1) Adipic acid and hexamethylenediamine", "2) Caprolactam", "3) Glycol and terephthalic acid", "4) Phenol and formaldehyde"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Polymers: Nylon 6,6",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_158",
        "actual_question": "[TS EAMCET 2018] Teflon is a polymer of",
        "options": ["1) Ethylene", "2) Propylene", "3) Tetrafluoroethylene", "4) Vinyl chloride"],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "Polymers: Teflon",
        "difficulty_tag": "Medium"
    },

    # --- Aldehydes & Ketones ---
    {
        "question_id": "EAMCET_CHEM_159",
        "actual_question": "[AP EAMCET 2022] Formaldehyde and acetaldehyde can be distinguished by",
        "options": ["1) Fehling's test", "2) Tollen's test", "3) Iodoform test", "4) Both Fehling's and Iodoform tests"],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "Aldehydes & Ketones: Distinction Tests",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_160",
        "actual_question": "[TS EAMCET 2021] The product of Cannizzaro reaction of formaldehyde with conc. NaOH is",
        "options": ["1) Methanol + sodium formate", "2) Ethanol + sodium acetate", "3) Only methanol", "4) Only sodium formate"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Aldehydes & Ketones: Cannizzaro Reaction",
        "difficulty_tag": "Difficult"
    },

    # --- Carboxylic Acids ---
    {
        "question_id": "EAMCET_CHEM_161",
        "actual_question": "[AP EAMCET 2019] The decreasing order of acidic strength is",
        "options": ["1) HCOOH > CH₃COOH > C₆H₅COOH", "2) CH₃COOH > HCOOH > C₆H₅COOH", "3) HCOOH > C₆H₅COOH > CH₃COOH", "4) C₆H₅COOH > HCOOH > CH₃COOH"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Carboxylic Acids: Acidic Strength Order",
        "difficulty_tag": "Medium"
    },

    # --- Haloalkanes ---
    {
        "question_id": "EAMCET_CHEM_162",
        "actual_question": "[TS EAMCET 2017] The correct order of reactivity towards SN1 reaction is",
        "options": ["1) CH₃Br > (CH₃)₂CHBr > (CH₃)₃CBr", "2) (CH₃)₃CBr > (CH₃)₂CHBr > CH₃Br", "3) (CH₃)₂CHBr > (CH₃)₃CBr > CH₃Br", "4) All same"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Haloalkanes: SN1 Reactivity",
        "difficulty_tag": "Medium"
    },

    # --- Redox & Stoichiometry ---
    {
        "question_id": "EAMCET_CHEM_163",
        "actual_question": "[AP EAMCET 2016] The equivalent weight of KMnO₄ in acidic medium is (molecular weight = 158)",
        "options": ["1) 158", "2) 79", "3) 52.67", "4) 31.6"],
        "correct_answer": 4,
        "subject": "Chemistry",
        "topic": "Redox Reactions: Equivalent Weight",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_CHEM_164",
        "actual_question": "[TS EAMCET 2015] The oxidation number of Cr in K₂Cr₂O₇ is",
        "options": ["1) +3", "2) +6", "3) +7", "4) +2"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Redox Reactions: Oxidation State",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_165",
        "actual_question": "[AP EAMCET 2020] In the extraction of aluminium, the electrolyte used is",
        "options": ["1) Pure Al₂O₃", "2) Al₂O₃ dissolved in cryolite", "3) Bauxite in HCl", "4) AlCl₃ solution"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Metallurgy: Hall-Heroult Process",
        "difficulty_tag": "Medium"
    },

    # ============================================================
    # MATHEMATICS — More PYQs (2015–2024) — Batch 2
    # ============================================================

    # --- Matrices & Determinants ---
    {
        "question_id": "EAMCET_MATHS_247",
        "actual_question": "[TS EAMCET 2022] If |-B| = 5, |BA^T| = 15, |P^TAP| = −27 for 3×3 matrices, then one value of |P| is",
        "options": ["1) 3", "2) −3", "3) √3", "4) −√3"],
        "correct_answer": 2,
        "subject": "Mathematics",
        "topic": "Matrices: Determinant Properties",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_MATHS_248",
        "actual_question": "[AP EAMCET 2024] If A is an orthogonal matrix, then |A| equals",
        "options": ["1) 0", "2) ±1", "3) 1 only", "4) Any real number"],
        "correct_answer": 2,
        "subject": "Mathematics",
        "topic": "Matrices: Orthogonal Matrix",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_249",
        "actual_question": "[TS EAMCET 2021] If A = [[1,2],[3,4]], then A² − 5A + I equals",
        "options": ["1) O (zero matrix)", "2) I", "3) A", "4) 2A"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Matrices: Cayley-Hamilton Theorem",
        "difficulty_tag": "Difficult"
    },

    # --- Trigonometry ---
    {
        "question_id": "EAMCET_MATHS_250",
        "actual_question": "[AP EAMCET 2023] The general solution of sin x = √3/2 is",
        "options": ["1) nπ + (−1)ⁿ π/3", "2) 2nπ ± π/3", "3) nπ + π/3", "4) nπ − π/3"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Trigonometry: General Solutions",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_251",
        "actual_question": "[TS EAMCET 2020] If tan A = 1/2 and tan B = 1/3, then A + B equals",
        "options": ["1) π/6", "2) π/4", "3) π/3", "4) π/2"],
        "correct_answer": 2,
        "subject": "Mathematics",
        "topic": "Trigonometry: Compound Angles",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_252",
        "actual_question": "[AP EAMCET 2018] In a triangle ABC, if a = 5, b = 12, c = 13, then the area of the triangle is",
        "options": ["1) 30", "2) 60", "3) 24", "4) 15"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Trigonometry: Area of Triangle",
        "difficulty_tag": "Medium"
    },

    # --- Coordinate Geometry ---
    {
        "question_id": "EAMCET_MATHS_253",
        "actual_question": "[TS EAMCET 2024] The distance between the parallel lines 3x + 4y + 7 = 0 and 3x + 4y − 18 = 0 is",
        "options": ["1) 5", "2) 25", "3) 1", "4) 25/7"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Straight Lines: Distance Between Parallel Lines",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_254",
        "actual_question": "[AP EAMCET 2022] The centre and radius of the circle x² + y² − 6x + 8y − 11 = 0 are",
        "options": ["1) (3, −4), r = 6", "2) (−3, 4), r = 6", "3) (3, −4), r = 36", "4) (−3, 4), r = 36"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Circles: Centre and Radius",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_255",
        "actual_question": "[TS EAMCET 2019] The equation of the hyperbola with foci (±5, 0) and transverse axis of length 6 is",
        "options": ["1) x²/9 − y²/16 = 1", "2) x²/16 − y²/9 = 1", "3) x²/25 − y²/16 = 1", "4) x²/9 − y²/25 = 1"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Coordinate Geometry: Hyperbola",
        "difficulty_tag": "Medium"
    },

    # --- Calculus ---
    {
        "question_id": "EAMCET_MATHS_256",
        "actual_question": "[AP EAMCET 2024] The value of ∫ (2x + 3)/(x² + 3x + 5) dx is",
        "options": ["1) log|x² + 3x + 5| + C", "2) 2log|x² + 3x + 5| + C", "3) (x² + 3x + 5)² + C", "4) 1/(x² + 3x + 5) + C"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Calculus: Integration by Substitution",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_257",
        "actual_question": "[TS EAMCET 2023] The function f(x) = x³ − 3x² + 3x − 100 is",
        "options": ["1) Increasing for all x", "2) Decreasing for all x", "3) Increasing for x > 1", "4) Decreasing for x > 1"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Calculus: Monotonicity",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_258",
        "actual_question": "[AP EAMCET 2021] If y = x^x, then dy/dx equals",
        "options": ["1) x^x(1 + log x)", "2) x⋅x^(x−1)", "3) x^x ⋅ log x", "4) x^(x+1)"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Calculus: Logarithmic Differentiation",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_MATHS_259",
        "actual_question": "[TS EAMCET 2017] The order and degree of the differential equation (d²y/dx²)³ + (dy/dx)² + sin(dy/dx) + 1 = 0 are",
        "options": ["1) 2, 3", "2) 2, not defined", "3) 3, 2", "4) 2, 2"],
        "correct_answer": 2,
        "subject": "Mathematics",
        "topic": "Differential Equations: Order and Degree",
        "difficulty_tag": "Difficult"
    },

    # --- Probability & Statistics ---
    {
        "question_id": "EAMCET_MATHS_260",
        "actual_question": "[AP EAMCET 2022] Two dice are thrown. The probability of getting a sum of 7 is",
        "options": ["1) 1/6", "2) 5/36", "3) 7/36", "4) 1/12"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Probability: Dice Problems",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_261",
        "actual_question": "[TS EAMCET 2020] If P(A) = 0.6, P(B) = 0.3 and P(A ∩ B) = 0.2, then P(A|B) is",
        "options": ["1) 1/3", "2) 2/3", "3) 1/2", "4) 3/5"],
        "correct_answer": 2,
        "subject": "Mathematics",
        "topic": "Probability: Conditional Probability",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_262",
        "actual_question": "[AP EAMCET 2019] The mean deviation about the mean of the data 2, 4, 6, 8, 10 is",
        "options": ["1) 2.4", "2) 3", "3) 2", "4) 4"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Statistics: Mean Deviation",
        "difficulty_tag": "Medium"
    },

    # --- Algebra ---
    {
        "question_id": "EAMCET_MATHS_263",
        "actual_question": "[TS EAMCET 2024] If ω is a complex cube root of unity, then (1 + ω)(1 + ω²)(1 + ω⁴)(1 + ω⁸) equals",
        "options": ["1) 0", "2) 1", "3) −1", "4) 2"],
        "correct_answer": 2,
        "subject": "Mathematics",
        "topic": "Complex Numbers: Cube Root of Unity",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_MATHS_264",
        "actual_question": "[AP EAMCET 2016] If α and β are roots of x² − 5x + 6 = 0, then α³ + β³ equals",
        "options": ["1) 35", "2) 45", "3) 55", "4) 65"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Quadratic Equations: Sum of Cubes of Roots",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_265",
        "actual_question": "[TS EAMCET 2015] The number of terms in the expansion of (a + b + c)ⁿ is",
        "options": ["1) n+1", "2) (n+1)(n+2)/2", "3) 2n+1", "4) n²"],
        "correct_answer": 2,
        "subject": "Mathematics",
        "topic": "Binomial Theorem: Multinomial Terms",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_MATHS_266",
        "actual_question": "[AP EAMCET 2017] If the sum of n terms of an AP is 3n² + 5n, then the common difference is",
        "options": ["1) 3", "2) 5", "3) 6", "4) 8"],
        "correct_answer": 3,
        "subject": "Mathematics",
        "topic": "Sequences & Series: AP from Sum",
        "difficulty_tag": "Medium"
    },

    # --- 3D Geometry & Vectors ---
    {
        "question_id": "EAMCET_MATHS_267",
        "actual_question": "[TS EAMCET 2023] The angle between the planes 2x + y − z = 3 and x − y + 2z = 5 is",
        "options": ["1) π/3", "2) π/4", "3) π/2", "4) π/6"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "3D Geometry: Angle Between Planes",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_268",
        "actual_question": "[AP EAMCET 2020] If a⃗ = 2î − 3ĵ + k̂ and b⃗ = −î + 2ĵ − k̂, then a⃗ ⋅ b⃗ equals",
        "options": ["1) −9", "2) −8", "3) 9", "4) 8"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Vectors: Dot Product",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_269",
        "actual_question": "[TS EAMCET 2018] The foot of the perpendicular from (1, 2, 3) to the plane x + y + z = 6 is",
        "options": ["1) (1, 2, 3)", "2) (2, 2, 2)", "3) (1, 1, 4)", "4) (3, 2, 1)"],
        "correct_answer": 2,
        "subject": "Mathematics",
        "topic": "3D Geometry: Foot of Perpendicular",
        "difficulty_tag": "Difficult"
    },

    # --- Mathematical Reasoning ---
    {
        "question_id": "EAMCET_MATHS_270",
        "actual_question": "[AP EAMCET 2023] The contrapositive of 'If a triangle is equilateral, then it is isosceles' is",
        "options": ["1) If a triangle is not isosceles, then it is not equilateral", "2) If a triangle is isosceles, then it is equilateral", "3) If a triangle is not equilateral, then it is not isosceles", "4) A triangle is equilateral and not isosceles"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Mathematical Reasoning: Contrapositive",
        "difficulty_tag": "Medium"
    },

    # --- Relations & Functions ---
    {
        "question_id": "EAMCET_MATHS_271",
        "actual_question": "[TS EAMCET 2022] If f(x) = 3x − 5, then f⁻¹(x) equals",
        "options": ["1) (x+5)/3", "2) (x−5)/3", "3) 3/(x−5)", "4) (5−x)/3"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Functions: Inverse Function",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_272",
        "actual_question": "[AP EAMCET 2015] The domain of f(x) = √(4 − x²) is",
        "options": ["1) [−2, 2]", "2) (−2, 2)", "3) [0, 2]", "4) (−∞, ∞)"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Functions: Domain",
        "difficulty_tag": "Medium"
    },

    # --- Continuity & Differentiability ---
    {
        "question_id": "EAMCET_MATHS_273",
        "actual_question": "[TS EAMCET 2024] The function f(x) = |x − 1| is",
        "options": ["1) Continuous but not differentiable at x = 1", "2) Differentiable at x = 1", "3) Not continuous at x = 1", "4) Neither continuous nor differentiable"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Calculus: Continuity and Differentiability",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_274",
        "actual_question": "[AP EAMCET 2021] Rolle's theorem is applicable to f(x) = x² − 4x + 3 in the interval",
        "options": ["1) [1, 3]", "2) [0, 4]", "3) [−1, 1]", "4) [2, 3]"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Calculus: Rolle's Theorem",
        "difficulty_tag": "Medium"
    },

    # --- Sets ---
    {
        "question_id": "EAMCET_MATHS_275",
        "actual_question": "[TS EAMCET 2019] If n(A) = 20, n(B) = 15, n(A ∪ B) = 25, then n(A ∩ B) is",
        "options": ["1) 10", "2) 5", "3) 15", "4) 20"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Sets: Inclusion-Exclusion",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_276",
        "actual_question": "[AP EAMCET 2017] The number of subsets of a set containing n elements is",
        "options": ["1) n", "2) 2n", "3) 2ⁿ", "4) n²"],
        "correct_answer": 3,
        "subject": "Mathematics",
        "topic": "Sets: Number of Subsets",
        "difficulty_tag": "Medium"
    },
]


def upload():
    print(f"Uploading {len(questions)} previous year EAMCET questions (Batch 2)...")
    success = 0
    failed = 0
    subject_counts = {}
    for q in questions:
        try:
            supabase.from_("golden_questions").upsert(q, on_conflict="question_id").execute()
            s = q["subject"]
            key = f"{s}"
            subject_counts[key] = subject_counts.get(key, 0) + 1
            print(f"  ✓ {q['question_id']} — [{q['difficulty_tag']}] {q['topic']}")
            success += 1
        except Exception as e:
            print(f"  ✗ {q['question_id']} FAILED: {e}")
            failed += 1

    print(f"\nDone: {success} uploaded, {failed} failed.")
    print(f"Subject breakdown: {subject_counts}")

if __name__ == "__main__":
    upload()
