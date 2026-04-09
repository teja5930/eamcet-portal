from supabase import create_client, Client

SUPABASE_URL = "https://ucipqjzpoaovpjjnopfb.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InVjaXBxanpwb2FvdnBqam5vcGZiIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NzU1MjA5NzAsImV4cCI6MjA5MTA5Njk3MH0.TNCNd2fcCFxCCzvu2rPVtsEXmZIeZvHDH3z9L_7lz1I"

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

questions = [
    # ============================================================
    # PHYSICS — Previous Year Questions (2015–2024)
    # ============================================================

    # --- Kinematics ---
    {
        "question_id": "EAMCET_PHY_116",
        "actual_question": "[AP EAMCET 2023] A body is projected horizontally from the top of a tall tower with a velocity of 30 m/s. At time t₁, its horizontal and vertical components of velocity are equal, and at time t₂, its horizontal and vertical displacements are equal. Then t₂ − t₁ is (g = 10 m/s²)",
        "options": ["1) 1 s", "2) 1.5 s", "3) 2 s", "4) 3 s"],
        "correct_answer": 4,
        "subject": "Physics",
        "topic": "Kinematics: Horizontal Projectile",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_117",
        "actual_question": "[TS EAMCET 2022] A stone is dropped from a height h. Simultaneously, another stone is thrown upward from the ground with a velocity u. The two stones meet at a height",
        "options": ["1) h/2 − u²/8g", "2) h/2", "3) h − u²/(2g)", "4) hu/(u + √(2gh))"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Kinematics: Relative Motion",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_118",
        "actual_question": "[AP EAMCET 2020] A particle is moving along a straight line with velocity v = 3t² + 2t + 1 m/s. The acceleration of the particle at t = 2 s is",
        "options": ["1) 10 m/s²", "2) 14 m/s²", "3) 12 m/s²", "4) 8 m/s²"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Kinematics: Variable Acceleration",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_119",
        "actual_question": "[TS EAMCET 2019] Two bodies are thrown vertically upward with velocities u₁ and u₂ (u₂ > u₁) simultaneously. The ratio of times taken by them to reach the ground is",
        "options": ["1) u₁/u₂", "2) u₂/u₁", "3) u₁²/u₂²", "4) 1:1"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Kinematics: Vertical Throw",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_120",
        "actual_question": "[AP EAMCET 2018] A ball is projected with a velocity of 20√2 m/s at 45° to the horizontal. The ball just clears two walls each of height 10 m. The distance between the two walls is (g = 10 m/s²)",
        "options": ["1) 20 m", "2) 30 m", "3) 40 m", "4) 20√2 m"],
        "correct_answer": 3,
        "subject": "Physics",
        "topic": "Kinematics: Projectile and Walls",
        "difficulty_tag": "Difficult"
    },

    # --- Laws of Motion ---
    {
        "question_id": "EAMCET_PHY_121",
        "actual_question": "[TS EAMCET 2024] A body of mass 5 kg is on a smooth surface. Two forces of 10 N and 6 N act on it making angles 60° and 120° with the positive x-axis respectively. The magnitude of acceleration is",
        "options": ["1) 2 m/s²", "2) √(136)/5 m/s²", "3) 2√2 m/s²", "4) √(28)/5 m/s²"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Laws of Motion: Force Resolution",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_122",
        "actual_question": "[AP EAMCET 2021] A 2 kg block is kept on a 4 kg block which is on a smooth surface. If μ between the blocks is 0.4, the maximum force that can be applied on the lower block so that both move together is (g = 10 m/s²)",
        "options": ["1) 8 N", "2) 12 N", "3) 16 N", "4) 24 N"],
        "correct_answer": 4,
        "subject": "Physics",
        "topic": "Laws of Motion: Blocks on Blocks",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_123",
        "actual_question": "[TS EAMCET 2020] A body of mass 10 kg is moving on a horizontal surface. The coefficient of kinetic friction is 0.2. The frictional force acting on the body is (g = 10 m/s²)",
        "options": ["1) 10 N", "2) 20 N", "3) 30 N", "4) 40 N"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Laws of Motion: Kinetic Friction",
        "difficulty_tag": "Medium"
    },

    # --- Work, Energy, Power ---
    {
        "question_id": "EAMCET_PHY_124",
        "actual_question": "[AP EAMCET 2022] A particle of mass 2 kg moves under a conservative force. If its potential energy at a point is U = (3x² − 4x + 7) J, the force acting on the particle at x = 1 m is",
        "options": ["1) −2 N", "2) 2 N", "3) 6 N", "4) −6 N"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Work, Energy and Power: Force from PE",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_125",
        "actual_question": "[TS EAMCET 2023] A machine gun fires 360 bullets per minute. Each bullet has a mass of 5 g and a velocity of 600 m/s. The power of the gun is",
        "options": ["1) 540 W", "2) 1080 W", "3) 5400 W", "4) 270 W"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Work, Energy and Power: Power Calculations",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_126",
        "actual_question": "[AP EAMCET 2017] A ball of mass m is dropped from height h on a floor. If the coefficient of restitution is e, the total distance travelled by the ball before coming to rest is",
        "options": ["1) h(1 + e²)/(1 − e²)", "2) h(1 − e²)/(1 + e²)", "3) h/(1 + e²)", "4) h/(1 − e²)"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Work, Energy and Power: Coefficient of Restitution",
        "difficulty_tag": "Difficult"
    },

    # --- Rotational Motion ---
    {
        "question_id": "EAMCET_PHY_127",
        "actual_question": "[TS EAMCET 2022] A disc of mass M and radius R is rotating about its axis with angular velocity ω. If a ring of mass M and radius R is placed gently on the disc coaxially, the final angular velocity is",
        "options": ["1) ω/2", "2) ω/3", "3) ω/4", "4) 2ω/3"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Rotational Motion: Conservation of Angular Momentum",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_128",
        "actual_question": "[AP EAMCET 2019] A solid sphere and a hollow sphere of the same mass and radius are released simultaneously from the top of an inclined plane. Which reaches the bottom first?",
        "options": ["1) Hollow sphere", "2) Solid sphere", "3) Both reach simultaneously", "4) Depends on angle"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Rotational Motion: Rolling on Incline",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_129",
        "actual_question": "[TS EAMCET 2018] The moment of inertia of a circular disc of mass M and radius R about an axis tangent to the disc and in its plane is",
        "options": ["1) MR²/4", "2) 5MR²/4", "3) 3MR²/2", "4) 3MR²/4"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Rotational Motion: Parallel Axis Theorem",
        "difficulty_tag": "Medium"
    },

    # --- Gravitation ---
    {
        "question_id": "EAMCET_PHY_130",
        "actual_question": "[AP EAMCET 2023] The ratio of the orbital speeds of two satellites of the Earth, one in orbit of radius r and the other in orbit of radius 4r, is",
        "options": ["1) 1:2", "2) 2:1", "3) 1:4", "4) 4:1"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Gravitation: Orbital Speed Ratio",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_131",
        "actual_question": "[TS EAMCET 2021] If the mass of Earth becomes half and its radius becomes half, the value of g on the surface will become",
        "options": ["1) g/4", "2) g/2", "3) g", "4) 2g"],
        "correct_answer": 4,
        "subject": "Physics",
        "topic": "Gravitation: Effect on g",
        "difficulty_tag": "Medium"
    },

    # --- Thermodynamics ---
    {
        "question_id": "EAMCET_PHY_132",
        "actual_question": "[AP EAMCET 2022] One mole of an ideal monoatomic gas is heated at constant pressure from 300 K to 500 K. The change in internal energy is (R = 8.314 J/mol⋅K)",
        "options": ["1) 2494 J", "2) 4157 J", "3) 1247 J", "4) 3326 J"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Thermodynamics: Internal Energy Change",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_133",
        "actual_question": "[TS EAMCET 2020] A refrigerator works between temperatures 260 K and 300 K. Its coefficient of performance is",
        "options": ["1) 6.5", "2) 7.5", "3) 13", "4) 0.133"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Thermodynamics: Refrigerator COP",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_134",
        "actual_question": "[AP EAMCET 2019] The work done in an isothermal process for an ideal gas depends on",
        "options": ["1) Temperature change", "2) Ratio of initial and final volumes", "3) Change in pressure only", "4) Change in internal energy"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Thermodynamics: Isothermal Work",
        "difficulty_tag": "Medium"
    },

    # --- Oscillations & Waves ---
    {
        "question_id": "EAMCET_PHY_135",
        "actual_question": "[TS EAMCET 2023] A particle executes SHM of amplitude A. At what displacement from the mean position is the kinetic energy equal to the potential energy?",
        "options": ["1) A/2", "2) A/√2", "3) A/4", "4) A√2"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Oscillations: KE equals PE in SHM",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_136",
        "actual_question": "[AP EAMCET 2021] The time period of a simple pendulum of length L on the surface of Moon is T. If the same pendulum is taken to Earth where g is 6 times that on Moon, the time period will be",
        "options": ["1) T/6", "2) T/√6", "3) 6T", "4) T√6"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Oscillations: Pendulum and Gravity",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_137",
        "actual_question": "[TS EAMCET 2019] The speed of a transverse wave on a string of linear mass density 0.04 kg/m under a tension of 16 N is",
        "options": ["1) 10 m/s", "2) 20 m/s", "3) 40 m/s", "4) 400 m/s"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Waves: Speed on String",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_138",
        "actual_question": "[AP EAMCET 2024] A closed organ pipe has a fundamental frequency of 200 Hz. The frequency of the second overtone is",
        "options": ["1) 400 Hz", "2) 600 Hz", "3) 800 Hz", "4) 1000 Hz"],
        "correct_answer": 4,
        "subject": "Physics",
        "topic": "Waves: Closed Pipe Overtones",
        "difficulty_tag": "Medium"
    },

    # --- Electrostatics ---
    {
        "question_id": "EAMCET_PHY_139",
        "actual_question": "[TS EAMCET 2024] Two identical metal spheres carrying charges +3Q and −Q are brought into contact and separated. The force between them when placed at distance d apart is (k = 1/4πε₀)",
        "options": ["1) kQ²/d²", "2) 3kQ²/d²", "3) kQ²/4d²", "4) 4kQ²/d²"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Electrostatics: Charge Sharing",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_140",
        "actual_question": "[AP EAMCET 2022] An electric dipole is placed in a uniform electric field E making angle θ with it. The torque on the dipole is",
        "options": ["1) pE cosθ", "2) pE sinθ", "3) pE tanθ", "4) pE"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Electrostatics: Electric Dipole",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_141",
        "actual_question": "[TS EAMCET 2020] A capacitor is charged to a potential V₀ and then disconnected from the battery. If the distance between the plates is doubled, the new potential difference is",
        "options": ["1) V₀/2", "2) V₀", "3) 2V₀", "4) 4V₀"],
        "correct_answer": 3,
        "subject": "Physics",
        "topic": "Electrostatics: Capacitor Charge Conservation",
        "difficulty_tag": "Difficult"
    },

    # --- Current Electricity ---
    {
        "question_id": "EAMCET_PHY_142",
        "actual_question": "[AP EAMCET 2023] A potentiometer wire of length 10 m has a resistance of 40 Ω. It is connected in series with a resistance of 760 Ω and a battery of EMF 2V. The potential gradient along the wire is",
        "options": ["1) 0.01 V/m", "2) 0.02 V/m", "3) 0.1 V/m", "4) 0.2 V/m"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Current Electricity: Potentiometer",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_143",
        "actual_question": "[TS EAMCET 2021] Two resistors of 6 Ω and 3 Ω are connected in parallel. The combination is connected in series with a 4 Ω resistor. The total resistance is",
        "options": ["1) 6 Ω", "2) 8 Ω", "3) 10 Ω", "4) 13 Ω"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Current Electricity: Series-Parallel Combination",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_144",
        "actual_question": "[AP EAMCET 2018] In a Wheatstone bridge, four resistances P = 100 Ω, Q = 10 Ω, R = 40 Ω, S = ? are connected. The bridge is balanced when S equals",
        "options": ["1) 2 Ω", "2) 4 Ω", "3) 8 Ω", "4) 400 Ω"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Current Electricity: Wheatstone Bridge Balance",
        "difficulty_tag": "Medium"
    },

    # --- Magnetism & EMI ---
    {
        "question_id": "EAMCET_PHY_145",
        "actual_question": "[TS EAMCET 2023] A straight wire of length 0.5 m carrying a current of 2 A is placed in a magnetic field of 0.4 T perpendicular to the wire. The force on the wire is",
        "options": ["1) 0.1 N", "2) 0.2 N", "3) 0.4 N", "4) 0.8 N"],
        "correct_answer": 3,
        "subject": "Physics",
        "topic": "Moving Charges and Magnetism: Force on Wire",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_146",
        "actual_question": "[AP EAMCET 2020] A coil of area 0.1 m² and 50 turns rotates in a magnetic field of 0.2 T. If it rotates at 300 rpm, the maximum EMF induced is",
        "options": ["1) 10π V", "2) π V", "3) 100π V", "4) 5π V"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Electromagnetic Induction: Rotating Coil",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_147",
        "actual_question": "[TS EAMCET 2018] The mutual inductance between two coils is 0.5 H. If the current in one coil changes from 2 A to 10 A in 0.01 s, the EMF induced in the other coil is",
        "options": ["1) 40 V", "2) 100 V", "3) 200 V", "4) 400 V"],
        "correct_answer": 4,
        "subject": "Physics",
        "topic": "Electromagnetic Induction: Mutual Inductance",
        "difficulty_tag": "Medium"
    },

    # --- AC & Optics ---
    {
        "question_id": "EAMCET_PHY_148",
        "actual_question": "[AP EAMCET 2024] The peak value of an AC voltage is 311 V. Its rms value is approximately",
        "options": ["1) 110 V", "2) 220 V", "3) 440 V", "4) 155 V"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Alternating Current: RMS Value",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_149",
        "actual_question": "[TS EAMCET 2022] In Young's double slit experiment using monochromatic light of wavelength 600 nm, the fringe width is 1 mm. If the wavelength is changed to 400 nm, the fringe width becomes",
        "options": ["1) 1.5 mm", "2) 0.67 mm", "3) 0.5 mm", "4) 2 mm"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Wave Optics: Fringe Width and Wavelength",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_150",
        "actual_question": "[AP EAMCET 2019] The refractive index of a medium for light of wavelength 4000 Å is 1.5. The speed of light in this medium is",
        "options": ["1) 1 × 10⁸ m/s", "2) 2 × 10⁸ m/s", "3) 3 × 10⁸ m/s", "4) 4.5 × 10⁸ m/s"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Ray Optics: Speed of Light in Medium",
        "difficulty_tag": "Medium"
    },

    # --- Modern Physics ---
    {
        "question_id": "EAMCET_PHY_151",
        "actual_question": "[TS EAMCET 2024] The ratio of de Broglie wavelengths of a proton and an alpha particle accelerated through the same potential difference is",
        "options": ["1) 2:1", "2) 1:2", "3) 2√2:1", "4) 1:2√2"],
        "correct_answer": 3,
        "subject": "Physics",
        "topic": "Dual Nature of Matter: de Broglie Wavelength Ratio",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_152",
        "actual_question": "[AP EAMCET 2021] The ground state energy of hydrogen atom is −13.6 eV. The energy of the photon emitted when electron transitions from n=3 to n=1 is",
        "options": ["1) 10.2 eV", "2) 12.09 eV", "3) 1.89 eV", "4) 13.6 eV"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Atoms: Energy Level Transitions",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_153",
        "actual_question": "[TS EAMCET 2017] In the nuclear reaction ₂He⁴ + ₇N¹⁴ → ₈O¹⁷ + X, the particle X is",
        "options": ["1) Proton", "2) Neutron", "3) Electron", "4) Positron"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Nuclear Physics: Nuclear Reactions",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_154",
        "actual_question": "[AP EAMCET 2016] The activity of a radioactive sample decreases to 1/16 of its initial value in 40 days. The half-life of the substance is",
        "options": ["1) 5 days", "2) 10 days", "3) 20 days", "4) 8 days"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Nuclear Physics: Activity and Half-Life",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_155",
        "actual_question": "[TS EAMCET 2015] A semiconductor diode in reverse bias acts as",
        "options": ["1) A conductor", "2) A very high resistance", "3) A low resistance", "4) A superconductor"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Semiconductor Devices: Reverse Bias",
        "difficulty_tag": "Medium"
    },

    # ============================================================
    # CHEMISTRY — Previous Year Questions (2015–2024)
    # ============================================================

    # --- Atomic Structure & Periodic Table ---
    {
        "question_id": "EAMCET_CHEM_116",
        "actual_question": "[TS EAMCET 2024] The correct order of first ionization energies is",
        "options": ["1) B > Be > N > C", "2) B < Be < C < N", "3) Be < B < C < N", "4) B < Be < N < C"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Periodic Table: Ionization Energy Order",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_CHEM_117",
        "actual_question": "[AP EAMCET 2023] The wavelength associated with an electron moving with a velocity of 10⁶ m/s is (h = 6.6 × 10⁻³⁴ J⋅s, m = 9.1 × 10⁻³¹ kg)",
        "options": ["1) 7.27 × 10⁻¹⁰ m", "2) 7.27 × 10⁻⁴ m", "3) 7.27 × 10⁻⁷ m", "4) 7.27 × 10⁻¹³ m"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Atomic Structure: de Broglie Wavelength",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_118",
        "actual_question": "[TS EAMCET 2022] The number of unpaired electrons in Fe³⁺ (Z = 26) is",
        "options": ["1) 3", "2) 4", "3) 5", "4) 6"],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "Atomic Structure: Unpaired Electrons",
        "difficulty_tag": "Medium"
    },

    # --- Chemical Bonding ---
    {
        "question_id": "EAMCET_CHEM_119",
        "actual_question": "[AP EAMCET 2021] The hybridization of the central atom in SF₆ is",
        "options": ["1) sp³d", "2) sp³d²", "3) sp³d³", "4) d²sp³"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Chemical Bonding: Hybridization",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_120",
        "actual_question": "[TS EAMCET 2020] Among H₂O, H₂S, H₂Se, H₂Te, the one with the highest boiling point is",
        "options": ["1) H₂O", "2) H₂S", "3) H₂Se", "4) H₂Te"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Chemical Bonding: Hydrogen Bonding",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_121",
        "actual_question": "[AP EAMCET 2018] The bond order of NO is",
        "options": ["1) 2", "2) 2.5", "3) 3", "4) 1.5"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Chemical Bonding: MOT Bond Order",
        "difficulty_tag": "Medium"
    },

    # --- Equilibrium & Thermodynamics ---
    {
        "question_id": "EAMCET_CHEM_122",
        "actual_question": "[TS EAMCET 2024] The pH of a 0.01 M NaOH solution is",
        "options": ["1) 2", "2) 10", "3) 12", "4) 14"],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "Ionic Equilibrium: pH of Strong Base",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_123",
        "actual_question": "[AP EAMCET 2023] For the equilibrium 2SO₂(g) + O₂(g) ⇌ 2SO₃(g), if the volume of the container is halved at constant temperature, the equilibrium will",
        "options": ["1) Shift to the left", "2) Shift to the right", "3) Remain unchanged", "4) Cannot be determined"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Chemical Equilibrium: Le Chatelier's Principle",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_124",
        "actual_question": "[TS EAMCET 2021] For an endothermic reaction at equilibrium, increasing temperature will",
        "options": ["1) Shift equilibrium to left", "2) Shift equilibrium to right", "3) Have no effect", "4) Only increase rate"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Chemical Equilibrium: Effect of Temperature",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_125",
        "actual_question": "[AP EAMCET 2019] The standard free energy change for a reaction with equilibrium constant K = 10 at 298 K is (R = 8.314 J/mol⋅K)",
        "options": ["1) −5.71 kJ/mol", "2) 5.71 kJ/mol", "3) −2.303 kJ/mol", "4) 2.303 kJ/mol"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Thermodynamics: Free Energy and Equilibrium",
        "difficulty_tag": "Difficult"
    },

    # --- Electrochemistry & Kinetics ---
    {
        "question_id": "EAMCET_CHEM_126",
        "actual_question": "[TS EAMCET 2023] The standard reduction potential of Ag⁺/Ag is +0.80 V and Cu²⁺/Cu is +0.34 V. In a galvanic cell made from these electrodes, the cathode is",
        "options": ["1) Cu", "2) Ag", "3) Both", "4) Neither"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Electrochemistry: Galvanic Cell",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_127",
        "actual_question": "[AP EAMCET 2022] For a first order reaction, 75% of the reaction is completed in 32 minutes. The half-life of the reaction is",
        "options": ["1) 8 min", "2) 16 min", "3) 24 min", "4) 32 min"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Chemical Kinetics: Half-Life Calculation",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_CHEM_128",
        "actual_question": "[TS EAMCET 2020] The rate of a reaction is given by r = k[A]²[B]. If the concentration of A is doubled and B is halved, the rate becomes",
        "options": ["1) Same", "2) Double", "3) Half", "4) Four times"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Chemical Kinetics: Rate Law",
        "difficulty_tag": "Medium"
    },

    # --- Organic Chemistry ---
    {
        "question_id": "EAMCET_CHEM_129",
        "actual_question": "[AP EAMCET 2024] The product of Wurtz-Fittig reaction between bromobenzene and methyl bromide in presence of Na/dry ether is",
        "options": ["1) Ethylbenzene", "2) Toluene", "3) Diphenylmethane", "4) Biphenyl"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Organic Chemistry: Wurtz-Fittig Reaction",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_130",
        "actual_question": "[TS EAMCET 2023] Which of the following undergoes SN2 reaction most readily?",
        "options": ["1) (CH₃)₃CBr", "2) (CH₃)₂CHBr", "3) CH₃CH₂Br", "4) CH₃Br"],
        "correct_answer": 4,
        "subject": "Chemistry",
        "topic": "Organic Chemistry: SN2 Reactivity",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_CHEM_131",
        "actual_question": "[AP EAMCET 2022] The decreasing order of reactivity of the following towards electrophilic aromatic substitution is: (I) Toluene (II) Benzene (III) Nitrobenzene (IV) Phenol",
        "options": ["1) IV > I > II > III", "2) I > IV > II > III", "3) IV > I > III > II", "4) I > II > III > IV"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Organic Chemistry: EAS Reactivity Order",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_CHEM_132",
        "actual_question": "[TS EAMCET 2021] The major product of reaction of phenol with bromine water is",
        "options": ["1) 2-Bromophenol", "2) 4-Bromophenol", "3) 2,4-Dibromophenol", "4) 2,4,6-Tribromophenol"],
        "correct_answer": 4,
        "subject": "Chemistry",
        "topic": "Organic Chemistry: Bromination of Phenol",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_133",
        "actual_question": "[AP EAMCET 2020] Tollen's reagent is",
        "options": ["1) Ammoniacal AgNO₃", "2) Ammoniacal CuSO₄", "3) Alkaline KMnO₄", "4) Acidic K₂Cr₂O₇"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Organic Chemistry: Tollen's Reagent",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_134",
        "actual_question": "[TS EAMCET 2019] The number of structural isomers possible for C₄H₁₀O (alcohols only) is",
        "options": ["1) 2", "2) 3", "3) 4", "4) 5"],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "Organic Chemistry: Structural Isomerism",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_135",
        "actual_question": "[AP EAMCET 2017] The product formed when ethanol is heated with excess concentrated H₂SO₄ at 170°C is",
        "options": ["1) Ethane", "2) Ethene", "3) Diethyl ether", "4) Ethanal"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Organic Chemistry: Dehydration of Alcohols",
        "difficulty_tag": "Medium"
    },

    # --- Inorganic Chemistry ---
    {
        "question_id": "EAMCET_CHEM_136",
        "actual_question": "[TS EAMCET 2024] Among the following, the strongest reducing agent is",
        "options": ["1) Li", "2) Na", "3) K", "4) Cs"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "s-Block Elements: Reducing Power",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_137",
        "actual_question": "[AP EAMCET 2023] The compound used in the manufacture of glass is",
        "options": ["1) CaCO₃", "2) Na₂SiO₃", "3) Na₂CO₃", "4) All of these"],
        "correct_answer": 4,
        "subject": "Chemistry",
        "topic": "s-Block Elements: Industrial Chemistry",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_138",
        "actual_question": "[TS EAMCET 2022] The geometry of [Ni(CN)₄]²⁻ is",
        "options": ["1) Tetrahedral", "2) Square planar", "3) Octahedral", "4) Trigonal bipyramidal"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Coordination Compounds: Geometry",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_CHEM_139",
        "actual_question": "[AP EAMCET 2020] KMnO₄ acts as an oxidizing agent in acidic medium. The change in oxidation state of Mn is",
        "options": ["1) +7 to +4", "2) +7 to +2", "3) +7 to +6", "4) +7 to 0"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "d-Block Elements: KMnO₄ in Acidic Medium",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_140",
        "actual_question": "[TS EAMCET 2018] The number of geometrical isomers of [Ma₂b₂] (square planar) is",
        "options": ["1) 1", "2) 2", "3) 3", "4) 4"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Coordination Compounds: Geometrical Isomerism",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_141",
        "actual_question": "[AP EAMCET 2016] Which of the following is a greenhouse gas?",
        "options": ["1) N₂", "2) O₂", "3) CO₂", "4) H₂"],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "Environmental Chemistry: Greenhouse Effect",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_142",
        "actual_question": "[TS EAMCET 2015] The process of zone refining is used for the purification of",
        "options": ["1) Copper", "2) Germanium", "3) Iron", "4) Aluminium"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Metallurgy: Zone Refining",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_143",
        "actual_question": "[AP EAMCET 2024] In the contact process for H₂SO₄ manufacture, the catalyst used is",
        "options": ["1) Fe₂O₃", "2) V₂O₅", "3) MnO₂", "4) Cr₂O₃"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "p-Block Elements: Contact Process",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_144",
        "actual_question": "[TS EAMCET 2023] Ozone layer depletion is mainly caused by",
        "options": ["1) CO₂", "2) CFCs", "3) SO₂", "4) NO₂"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Environmental Chemistry: Ozone Depletion",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_145",
        "actual_question": "[AP EAMCET 2019] The hybridization and shape of PCl₅ molecule are",
        "options": ["1) sp³d, trigonal bipyramidal", "2) sp³d², octahedral", "3) sp³, tetrahedral", "4) dsp³, square pyramidal"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Chemical Bonding: PCl₅ Structure",
        "difficulty_tag": "Medium"
    },

    # ============================================================
    # MATHEMATICS — Previous Year Questions (2015–2024)
    # ============================================================

    {
        "question_id": "EAMCET_MATHS_227",
        "actual_question": "[TS EAMCET 2022] If A is a 3×3 matrix and |A| = 1/2, then |A⁻¹(Adj(Adj A))|⁻¹ equals",
        "options": ["1) 2", "2) 4", "3) 8", "4) 16"],
        "correct_answer": 3,
        "subject": "Mathematics",
        "topic": "Matrices: Adjoint Properties",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_MATHS_228",
        "actual_question": "[AP EAMCET 2023] If f(x) = x³ − 3x + 2, then the number of real roots of f(x) = 0 is",
        "options": ["1) 1", "2) 2", "3) 3", "4) 0"],
        "correct_answer": 2,
        "subject": "Mathematics",
        "topic": "Calculus: Roots of Cubic",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_229",
        "actual_question": "[TS EAMCET 2024] The value of lim(x→0) (sin5x)/(3x) is",
        "options": ["1) 5/3", "2) 3/5", "3) 1", "4) 0"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Calculus: Limits",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_230",
        "actual_question": "[AP EAMCET 2022] ∫₀^π sin²x dx equals",
        "options": ["1) 0", "2) π/4", "3) π/2", "4) π"],
        "correct_answer": 3,
        "subject": "Mathematics",
        "topic": "Calculus: Definite Integration",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_231",
        "actual_question": "[TS EAMCET 2021] The derivative of e^(sin x) with respect to x is",
        "options": ["1) e^(sin x)", "2) cos x ⋅ e^(sin x)", "3) sin x ⋅ e^(cos x)", "4) e^(cos x)"],
        "correct_answer": 2,
        "subject": "Mathematics",
        "topic": "Calculus: Chain Rule Differentiation",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_232",
        "actual_question": "[AP EAMCET 2020] The area bounded by the curve y = x², the x-axis, and the lines x = 1 and x = 3 is",
        "options": ["1) 26/3", "2) 8", "3) 9", "4) 26"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Calculus: Area Under Curve",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_233",
        "actual_question": "[TS EAMCET 2019] The general solution of dy/dx = y/x is",
        "options": ["1) y = cx", "2) y = cx²", "3) y = c/x", "4) y = ce^x"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Calculus: Differential Equations",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_234",
        "actual_question": "[AP EAMCET 2024] If the vectors a = 2î + 3ĵ + k̂ and b = î − ĵ + 2k̂, then a × b equals",
        "options": ["1) 7î − 3ĵ − 5k̂", "2) 7î + 3ĵ − 5k̂", "3) −7î + 3ĵ + 5k̂", "4) 7î − 3ĵ + 5k̂"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Vectors: Cross Product",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_235",
        "actual_question": "[TS EAMCET 2023] The eccentricity of the ellipse x²/25 + y²/16 = 1 is",
        "options": ["1) 3/5", "2) 4/5", "3) 3/4", "4) 5/3"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Coordinate Geometry: Ellipse",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_236",
        "actual_question": "[AP EAMCET 2021] The equation of the tangent to the circle x² + y² = 25 at the point (3, 4) is",
        "options": ["1) 3x + 4y = 25", "2) 4x + 3y = 25", "3) 3x − 4y = 25", "4) x + y = 7"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Coordinate Geometry: Tangent to Circle",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_237",
        "actual_question": "[TS EAMCET 2020] The shortest distance between the lines (x−1)/2 = (y−2)/3 = (z−3)/4 and (x−2)/3 = (y−4)/4 = (z−5)/5 is",
        "options": ["1) 1/√6", "2) 1/√3", "3) √6", "4) 0"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "3D Geometry: Shortest Distance Between Lines",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_MATHS_238",
        "actual_question": "[AP EAMCET 2018] The value of sin⁻¹(sin 7π/6) is",
        "options": ["1) 7π/6", "2) −π/6", "3) π/6", "4) 5π/6"],
        "correct_answer": 2,
        "subject": "Mathematics",
        "topic": "Trigonometry: Inverse Functions",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_239",
        "actual_question": "[TS EAMCET 2017] The number of ways of selecting 4 letters from the word 'MATHEMATICS' is",
        "options": ["1) 136", "2) 330", "3) 70", "4) 63"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Permutations & Combinations: Selection with Repetition",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_MATHS_240",
        "actual_question": "[AP EAMCET 2016] If the mean of a binomial distribution is 4 and variance is 3, then the value of n is",
        "options": ["1) 12", "2) 16", "3) 4", "4) 8"],
        "correct_answer": 2,
        "subject": "Mathematics",
        "topic": "Probability: Binomial Distribution",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_MATHS_241",
        "actual_question": "[TS EAMCET 2024] The coefficient of x³ in the expansion of (1 + x)¹⁰ is",
        "options": ["1) 120", "2) 45", "3) 10", "4) 210"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Binomial Theorem: Coefficient Finding",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_242",
        "actual_question": "[AP EAMCET 2023] The sum of the series 1 + 3 + 5 + ... + 99 is",
        "options": ["1) 2500", "2) 2450", "3) 5000", "4) 4950"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Sequences & Series: Sum of Odd Numbers",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_243",
        "actual_question": "[TS EAMCET 2022] If |z − 2 + 3i| = 4, then z represents a circle with center and radius",
        "options": ["1) (2, −3), r = 4", "2) (−2, 3), r = 4", "3) (2, 3), r = 4", "4) (−2, −3), r = 4"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Complex Numbers: Locus",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_244",
        "actual_question": "[AP EAMCET 2015] The angle between the pair of lines given by x² + 4xy + y² = 0 is",
        "options": ["1) 60°", "2) 45°", "3) 90°", "4) 30°"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Coordinate Geometry: Pair of Lines",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_MATHS_245",
        "actual_question": "[TS EAMCET 2016] The length of the latus rectum of the parabola y² = 12x is",
        "options": ["1) 3", "2) 6", "3) 12", "4) 24"],
        "correct_answer": 3,
        "subject": "Mathematics",
        "topic": "Coordinate Geometry: Parabola",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_246",
        "actual_question": "[AP EAMCET 2024] The value of ∫ dx/(1 + x²) from 0 to 1 is",
        "options": ["1) π/2", "2) π/4", "3) π", "4) π/6"],
        "correct_answer": 2,
        "subject": "Mathematics",
        "topic": "Calculus: Standard Integrals",
        "difficulty_tag": "Medium"
    },
]

def upload():
    print(f"Uploading {len(questions)} previous year EAMCET questions...")
    success = 0
    failed = 0
    subject_counts = {}
    for q in questions:
        try:
            supabase.from_("golden_questions").upsert(q, on_conflict="question_id").execute()
            s = q["subject"]
            d = q["difficulty_tag"]
            key = f"{s}"
            subject_counts[key] = subject_counts.get(key, 0) + 1
            print(f"  ✓ {q['question_id']} — [{d}] {q['topic']}")
            success += 1
        except Exception as e:
            print(f"  ✗ {q['question_id']} FAILED: {e}")
            failed += 1

    print(f"\nDone: {success} uploaded, {failed} failed.")
    print(f"Subject breakdown: {subject_counts}")

if __name__ == "__main__":
    upload()
