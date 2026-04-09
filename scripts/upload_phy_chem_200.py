from supabase import create_client, Client

SUPABASE_URL = "https://ucipqjzpoaovpjjnopfb.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InVjaXBxanpwb2FvdnBqam5vcGZiIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NzU1MjA5NzAsImV4cCI6MjA5MTA5Njk3MH0.TNCNd2fcCFxCCzvu2rPVtsEXmZIeZvHDH3z9L_7lz1I"

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

questions = [
    # ============================================================
    # PHYSICS — 100 Questions (PHY_176 to PHY_275)
    # Focus: HIGH-WEIGHTAGE EAMCET topics with gaps
    # ============================================================

    # ===== MECHANICS (Highest weightage ~25%) =====

    # --- Kinematics (need more numerical problems) ---
    {
        "question_id": "EAMCET_PHY_176",
        "actual_question": "A car starts from rest and accelerates uniformly at 2 m/s² for 10 s, then moves with constant velocity for 20 s, and finally decelerates uniformly to rest in 5 s. The total distance covered is",
        "options": ["1) 350 m", "2) 500 m", "3) 525 m", "4) 450 m"],
        "correct_answer": 3,
        "subject": "Physics",
        "topic": "Kinematics: Non-uniform Motion",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_177",
        "actual_question": "A ball is thrown vertically upward with velocity 40 m/s. The velocity of the ball after 3 s is (g = 10 m/s²)",
        "options": ["1) 10 m/s upward", "2) 10 m/s downward", "3) 30 m/s upward", "4) 20 m/s downward"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Kinematics: Vertical Motion",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_178",
        "actual_question": "Two projectiles are fired at angles 30° and 60° with the same speed. The ratio of their ranges is",
        "options": ["1) 1:√3", "2) √3:1", "3) 1:1", "4) 1:2"],
        "correct_answer": 3,
        "subject": "Physics",
        "topic": "Kinematics: Complementary Angle Projectiles",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_179",
        "actual_question": "A particle moves in a circle of radius 20 cm with a constant speed of 2 m/s. The centripetal acceleration is",
        "options": ["1) 10 m/s²", "2) 20 m/s²", "3) 40 m/s²", "4) 5 m/s²"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Kinematics: Circular Motion",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_180",
        "actual_question": "The position of a particle is given by x = 2t³ − 5t² + 4. The velocity at t = 2 s is",
        "options": ["1) 4 m/s", "2) 8 m/s", "3) 12 m/s", "4) 24 m/s"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Kinematics: Calculus-based Motion",
        "difficulty_tag": "Difficult"
    },

    # --- Laws of Motion (high weightage) ---
    {
        "question_id": "EAMCET_PHY_181",
        "actual_question": "A body of mass 5 kg rests on a rough horizontal surface (μ = 0.3). The minimum force required to just move the body is (g = 10 m/s²)",
        "options": ["1) 10 N", "2) 15 N", "3) 20 N", "4) 50 N"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Laws of Motion: Static Friction",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_182",
        "actual_question": "A lift of mass 1000 kg moves upward with acceleration 2 m/s². The tension in the cable is (g = 10 m/s²)",
        "options": ["1) 10000 N", "2) 12000 N", "3) 8000 N", "4) 2000 N"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Laws of Motion: Lift Problems",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_183",
        "actual_question": "A body of mass 2 kg is moving on a circular path of radius 1 m with a speed of 4 m/s. The centripetal force acting on the body is",
        "options": ["1) 8 N", "2) 16 N", "3) 32 N", "4) 64 N"],
        "correct_answer": 3,
        "subject": "Physics",
        "topic": "Laws of Motion: Centripetal Force",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_184",
        "actual_question": "Three blocks of masses 3 kg, 2 kg, and 1 kg are connected by strings and pulled by a force F = 24 N on a smooth surface. The tension in the string between 3 kg and 2 kg blocks is",
        "options": ["1) 4 N", "2) 8 N", "3) 12 N", "4) 16 N"],
        "correct_answer": 3,
        "subject": "Physics",
        "topic": "Laws of Motion: Connected Bodies",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_185",
        "actual_question": "A block slides down an inclined plane of inclination 30° with uniform velocity. The coefficient of kinetic friction is",
        "options": ["1) 1/√3", "2) √3", "3) 1/2", "4) √3/2"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Laws of Motion: Friction on Incline",
        "difficulty_tag": "Medium"
    },

    # --- Work, Energy & Power (high weightage) ---
    {
        "question_id": "EAMCET_PHY_186",
        "actual_question": "A force F = (3î + 4ĵ) N displaces a particle from (1, 2) m to (3, 4) m. The work done by the force is",
        "options": ["1) 14 J", "2) 10 J", "3) 7 J", "4) 20 J"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Work, Energy and Power: Vector Work Done",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_187",
        "actual_question": "A bullet of mass 20 g moving at 200 m/s embeds itself in a block of mass 980 g. The velocity of the block-bullet system after collision is",
        "options": ["1) 2 m/s", "2) 4 m/s", "3) 10 m/s", "4) 20 m/s"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Work, Energy and Power: Inelastic Collision",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_188",
        "actual_question": "A pump raises water through a height of 10 m and delivers it at a velocity of 5 m/s. If the mass flow rate is 200 kg/min, the power of the pump is (g = 10 m/s²)",
        "options": ["1) 375 W", "2) 500 W", "3) 750 W", "4) 250 W"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Work, Energy and Power: Pump Power",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_189",
        "actual_question": "If the kinetic energy of a body is increased by 300%, the percentage increase in its momentum is",
        "options": ["1) 100%", "2) 150%", "3) 200%", "4) 50%"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Work, Energy and Power: KE-Momentum Relation",
        "difficulty_tag": "Medium"
    },

    # --- Rotational Motion (important) ---
    {
        "question_id": "EAMCET_PHY_190",
        "actual_question": "A uniform disc of mass 2 kg and radius 0.5 m has a moment of inertia about an axis through its centre perpendicular to its plane equal to",
        "options": ["1) 0.25 kg⋅m²", "2) 0.5 kg⋅m²", "3) 1 kg⋅m²", "4) 0.125 kg⋅m²"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Rotational Motion: Disc MOI",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_191",
        "actual_question": "A solid cylinder rolls down an inclined plane without slipping. The fraction of its total energy that is translational is",
        "options": ["1) 1/2", "2) 1/3", "3) 2/3", "4) 3/4"],
        "correct_answer": 3,
        "subject": "Physics",
        "topic": "Rotational Motion: Rolling Energy Partition",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_192",
        "actual_question": "The angular momentum of a particle of mass m moving in a circle of radius r with angular velocity ω is",
        "options": ["1) mr²ω", "2) mrω", "3) mω/r", "4) mr²/ω"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Rotational Motion: Angular Momentum",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_193",
        "actual_question": "A torque of 10 N⋅m is applied to a wheel of moment of inertia 5 kg⋅m². The angular acceleration produced is",
        "options": ["1) 2 rad/s²", "2) 50 rad/s²", "3) 0.5 rad/s²", "4) 15 rad/s²"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Rotational Motion: Torque and Angular Acceleration",
        "difficulty_tag": "Medium"
    },

    # --- Gravitation ---
    {
        "question_id": "EAMCET_PHY_194",
        "actual_question": "The acceleration due to gravity at a height equal to the radius of earth R above the surface is",
        "options": ["1) g/2", "2) g/4", "3) g", "4) g/9"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Gravitation: g at Height",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_195",
        "actual_question": "The escape velocity from the surface of a planet of mass M and radius R is",
        "options": ["1) √(GM/R)", "2) √(2GM/R)", "3) √(GM/2R)", "4) 2√(GM/R)"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Gravitation: Escape Velocity Formula",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_196",
        "actual_question": "The time period of a satellite orbiting close to the surface of the earth is approximately (R = 6400 km, g = 9.8 m/s²)",
        "options": ["1) 24 hours", "2) 12 hours", "3) 84.6 minutes", "4) 42.3 minutes"],
        "correct_answer": 3,
        "subject": "Physics",
        "topic": "Gravitation: Satellite Period",
        "difficulty_tag": "Difficult"
    },

    # ===== THERMODYNAMICS & HEAT (Weightage ~15%) =====

    {
        "question_id": "EAMCET_PHY_197",
        "actual_question": "In an adiabatic process for an ideal gas, the relation between pressure and volume is PVᵞ = constant. For a diatomic gas, γ equals",
        "options": ["1) 5/3", "2) 7/5", "3) 4/3", "4) 9/7"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Thermodynamics: Gamma for Diatomic Gas",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_198",
        "actual_question": "Two moles of an ideal gas at temperature T undergo isobaric expansion. If the temperature changes to 2T, the work done by the gas is",
        "options": ["1) RT", "2) 2RT", "3) 4RT", "4) nRT"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Thermodynamics: Isobaric Work",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_199",
        "actual_question": "A Carnot engine has an efficiency of 40%. If the temperature of the sink is 300 K, the temperature of the source is",
        "options": ["1) 420 K", "2) 500 K", "3) 750 K", "4) 600 K"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Thermodynamics: Carnot Efficiency",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_200",
        "actual_question": "The specific heat of a gas at constant pressure is always greater than at constant volume because",
        "options": ["1) Gas expands at constant pressure and does work", "2) Gas does not expand at constant volume", "3) Internal energy increases more at constant pressure", "4) Both 1 and 2"],
        "correct_answer": 4,
        "subject": "Physics",
        "topic": "Thermodynamics: Cp vs Cv",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_201",
        "actual_question": "An ideal gas undergoes free expansion (expansion into vacuum). The temperature of the gas",
        "options": ["1) Increases", "2) Decreases", "3) Remains same", "4) First increases then decreases"],
        "correct_answer": 3,
        "subject": "Physics",
        "topic": "Thermodynamics: Free Expansion",
        "difficulty_tag": "Medium"
    },

    # --- Kinetic Theory ---
    {
        "question_id": "EAMCET_PHY_202",
        "actual_question": "The ratio of rms speeds of O₂ and H₂ at the same temperature is",
        "options": ["1) 1:4", "2) 4:1", "3) 1:2", "4) 2:1"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Kinetic Theory: Speed Ratio",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_203",
        "actual_question": "The average kinetic energy of a gas molecule at temperature T is (k = Boltzmann constant)",
        "options": ["1) kT", "2) 3kT/2", "3) kT/2", "4) 5kT/2"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Kinetic Theory: Average KE",
        "difficulty_tag": "Medium"
    },

    # ===== ELECTROSTATICS & CURRENT ELECTRICITY (~20%) =====

    {
        "question_id": "EAMCET_PHY_204",
        "actual_question": "The electric field at a distance r from a point charge Q in vacuum is",
        "options": ["1) Q/(4πε₀r²)", "2) Q/(4πε₀r)", "3) Q²/(4πε₀r²)", "4) Q/(4πε₀r³)"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Electrostatics: Electric Field Due to Point Charge",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_205",
        "actual_question": "Three capacitors of 2 μF, 3 μF, and 6 μF are connected in series. The equivalent capacitance is",
        "options": ["1) 1 μF", "2) 11 μF", "3) 6 μF", "4) 0.5 μF"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Electrostatics: Capacitors in Series",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_206",
        "actual_question": "The electric potential at a point on the axial line of a short electric dipole at distance r from its centre is proportional to",
        "options": ["1) 1/r", "2) 1/r²", "3) 1/r³", "4) r²"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Electrostatics: Dipole Potential",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_207",
        "actual_question": "A parallel plate capacitor with air has capacitance C. If a dielectric of constant K is inserted between the plates, the new capacitance is",
        "options": ["1) C/K", "2) KC", "3) C + K", "4) C − K"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Electrostatics: Dielectric in Capacitor",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_208",
        "actual_question": "A wire of resistance 12 Ω is bent in the form of a circle. The effective resistance between two diametrically opposite points is",
        "options": ["1) 12 Ω", "2) 6 Ω", "3) 3 Ω", "4) 24 Ω"],
        "correct_answer": 3,
        "subject": "Physics",
        "topic": "Current Electricity: Wire Bent in Circle",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_209",
        "actual_question": "The internal resistance of a cell of EMF 1.5 V is 1 Ω. When connected to a 4 Ω external resistance, the current in the circuit is",
        "options": ["1) 0.3 A", "2) 0.375 A", "3) 1.5 A", "4) 0.5 A"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Current Electricity: EMF and Internal Resistance",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_210",
        "actual_question": "The resistivity of a conductor depends on",
        "options": ["1) Length", "2) Area", "3) Material and temperature", "4) Applied voltage"],
        "correct_answer": 3,
        "subject": "Physics",
        "topic": "Current Electricity: Resistivity",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_211",
        "actual_question": "In a potentiometer, the balancing length for a cell of EMF 1.5 V is 75 cm. The balancing length for another cell of EMF 2.5 V using the same potentiometer is",
        "options": ["1) 100 cm", "2) 125 cm", "3) 150 cm", "4) 45 cm"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Current Electricity: Potentiometer Comparison",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_212",
        "actual_question": "The power dissipated in a 4 Ω resistor carrying 3 A current is",
        "options": ["1) 12 W", "2) 36 W", "3) 48 W", "4) 9 W"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Current Electricity: Power Dissipation",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_213",
        "actual_question": "Kirchhoff's junction rule is based on conservation of",
        "options": ["1) Energy", "2) Charge", "3) Momentum", "4) Mass"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Current Electricity: Kirchhoff's Laws",
        "difficulty_tag": "Medium"
    },

    # ===== MAGNETISM & EMI (~12%) =====

    {
        "question_id": "EAMCET_PHY_214",
        "actual_question": "The magnetic field at the centre of a circular coil of radius R carrying current I is",
        "options": ["1) μ₀I/2R", "2) μ₀I/R", "3) μ₀I/4πR", "4) μ₀I²/2R"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Moving Charges and Magnetism: Field at Centre of Coil",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_215",
        "actual_question": "A charged particle enters a uniform magnetic field perpendicular to it. The path of the particle is",
        "options": ["1) Straight line", "2) Parabola", "3) Circle", "4) Ellipse"],
        "correct_answer": 3,
        "subject": "Physics",
        "topic": "Moving Charges and Magnetism: Charged Particle Path",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_216",
        "actual_question": "The magnetic moment of a current loop of area A carrying current I is",
        "options": ["1) IA", "2) I/A", "3) A/I", "4) I²A"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Moving Charges and Magnetism: Magnetic Moment",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_217",
        "actual_question": "A metallic rod of length 1 m moves with velocity 5 m/s perpendicular to a magnetic field of 0.4 T. The EMF induced in the rod is",
        "options": ["1) 1 V", "2) 2 V", "3) 0.5 V", "4) 4 V"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Electromagnetic Induction: Motional EMF",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_218",
        "actual_question": "Lenz's law is a consequence of conservation of",
        "options": ["1) Charge", "2) Momentum", "3) Energy", "4) Mass"],
        "correct_answer": 3,
        "subject": "Physics",
        "topic": "Electromagnetic Induction: Lenz's Law",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_219",
        "actual_question": "The self-inductance of a solenoid of length l, cross-sectional area A, and N turns is",
        "options": ["1) μ₀N²A/l", "2) μ₀NA/l", "3) μ₀N²l/A", "4) μ₀NA²/l"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Electromagnetic Induction: Self Inductance",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_220",
        "actual_question": "The current in an LR circuit at time t after closing the switch is given by I = I₀(1 − e^(−t/τ)). The time constant τ equals",
        "options": ["1) L/R", "2) R/L", "3) LR", "4) √(L/R)"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Electromagnetic Induction: LR Circuit Time Constant",
        "difficulty_tag": "Medium"
    },

    # ===== AC CIRCUITS =====
    {
        "question_id": "EAMCET_PHY_221",
        "actual_question": "In a series LCR circuit at resonance, the impedance is equal to",
        "options": ["1) √(R² + (XL − XC)²)", "2) R", "3) XL", "4) XC"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Alternating Current: LCR Resonance",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_222",
        "actual_question": "A transformer has 500 turns in the primary and 5000 turns in the secondary. If the primary voltage is 220 V, the secondary voltage is",
        "options": ["1) 22 V", "2) 220 V", "3) 2200 V", "4) 11 V"],
        "correct_answer": 3,
        "subject": "Physics",
        "topic": "Alternating Current: Transformer",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_223",
        "actual_question": "The power factor of a series LCR circuit at resonance is",
        "options": ["1) 0", "2) 0.5", "3) 1", "4) ∞"],
        "correct_answer": 3,
        "subject": "Physics",
        "topic": "Alternating Current: Power Factor",
        "difficulty_tag": "Medium"
    },

    # ===== OPTICS (~10%) =====

    {
        "question_id": "EAMCET_PHY_224",
        "actual_question": "The focal length of a concave mirror is 15 cm. An object is placed 30 cm from the mirror. The image is formed at",
        "options": ["1) 30 cm, real", "2) 10 cm, real", "3) 30 cm, virtual", "4) 15 cm, real"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Ray Optics: Concave Mirror Image",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_225",
        "actual_question": "The critical angle for total internal reflection for a medium of refractive index √2 is",
        "options": ["1) 30°", "2) 45°", "3) 60°", "4) 90°"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Ray Optics: Critical Angle",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_226",
        "actual_question": "Two thin lenses of focal lengths +20 cm and −10 cm are placed in contact. The power of the combination is",
        "options": ["1) −5 D", "2) +5 D", "3) −15 D", "4) +15 D"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Ray Optics: Combination of Lenses Power",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_227",
        "actual_question": "A ray of light passes from glass (μ = 1.5) to water (μ = 4/3). The critical angle is",
        "options": ["1) sin⁻¹(8/9)", "2) sin⁻¹(2/3)", "3) sin⁻¹(3/4)", "4) sin⁻¹(9/8)"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Ray Optics: Critical Angle Glass-Water",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_228",
        "actual_question": "In Young's double slit experiment, the fringe width is 0.5 mm. If the distance between the slits is halved and the distance to the screen is doubled, the new fringe width is",
        "options": ["1) 0.5 mm", "2) 1 mm", "3) 2 mm", "4) 4 mm"],
        "correct_answer": 3,
        "subject": "Physics",
        "topic": "Wave Optics: YDSE Fringe Width Variation",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_229",
        "actual_question": "In a single slit diffraction experiment, if the width of the slit is doubled, the central maximum becomes",
        "options": ["1) Broader and brighter", "2) Narrower and brighter", "3) Broader and dimmer", "4) Same"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Wave Optics: Single Slit Width Effect",
        "difficulty_tag": "Medium"
    },

    # ===== MODERN PHYSICS (~10%) =====

    {
        "question_id": "EAMCET_PHY_230",
        "actual_question": "The photoelectric current depends on",
        "options": ["1) Frequency of light", "2) Intensity of light", "3) Work function", "4) Wavelength of light"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Photoelectric Effect: Current Dependence",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_231",
        "actual_question": "The radius of the first Bohr orbit of hydrogen is r₁. The radius of the third orbit is",
        "options": ["1) 3r₁", "2) 9r₁", "3) 27r₁", "4) r₁/3"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Atoms: Bohr Radius",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_232",
        "actual_question": "The energy of the electron in the nth orbit of hydrogen is −13.6/n² eV. The ionization energy of hydrogen from n = 2 state is",
        "options": ["1) 3.4 eV", "2) 13.6 eV", "3) 10.2 eV", "4) 1.51 eV"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Atoms: Ionization Energy",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_233",
        "actual_question": "The binding energy per nucleon is maximum for",
        "options": ["1) ₁H¹", "2) ₂₆Fe⁵⁶", "3) ₉₂U²³⁸", "4) ₂He⁴"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Nuclear Physics: Binding Energy Per Nucleon",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_234",
        "actual_question": "If N₀ is the initial number of radioactive atoms and λ is the decay constant, the number remaining after time t is",
        "options": ["1) N₀e^(−λt)", "2) N₀e^(λt)", "3) N₀(1 − e^(−λt))", "4) N₀/λt"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Nuclear Physics: Decay Law",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_235",
        "actual_question": "In nuclear fission, the mass defect is converted to energy according to",
        "options": ["1) E = mc", "2) E = mc²", "3) E = m/c²", "4) E = m²c"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Nuclear Physics: Mass-Energy Equivalence",
        "difficulty_tag": "Medium"
    },

    # ===== SEMICONDUCTORS =====
    {
        "question_id": "EAMCET_PHY_236",
        "actual_question": "The energy gap of silicon at room temperature is approximately",
        "options": ["1) 0.7 eV", "2) 1.1 eV", "3) 0.3 eV", "4) 3.0 eV"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Semiconductor Devices: Energy Gap",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_237",
        "actual_question": "In a full wave rectifier using two diodes, the output frequency is _____ times the input frequency",
        "options": ["1) Same", "2) Double", "3) Half", "4) Four times"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Semiconductor Devices: Full Wave Rectifier",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_238",
        "actual_question": "The Boolean expression for a NOR gate is",
        "options": ["1) Y = A + B", "2) Y = A⋅B", "3) Y = (A + B)'", "4) Y = (A⋅B)'"],
        "correct_answer": 3,
        "subject": "Physics",
        "topic": "Semiconductor Devices: NOR Gate",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_239",
        "actual_question": "Zener diode is used as a",
        "options": ["1) Rectifier", "2) Amplifier", "3) Voltage regulator", "4) Oscillator"],
        "correct_answer": 3,
        "subject": "Physics",
        "topic": "Semiconductor Devices: Zener Diode Application",
        "difficulty_tag": "Medium"
    },

    # ===== OSCILLATIONS & WAVES =====
    {
        "question_id": "EAMCET_PHY_240",
        "actual_question": "A body of mass 0.5 kg attached to a spring of spring constant 200 N/m executes SHM. The time period is",
        "options": ["1) π/10 s", "2) π/5 s", "3) π/20 s", "4) 2π/10 s"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Oscillations: Spring-Mass Time Period",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_241",
        "actual_question": "The velocity of a particle in SHM at the mean position is",
        "options": ["1) Zero", "2) Maximum", "3) Minimum (non-zero)", "4) Half of maximum"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Oscillations: Velocity in SHM",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_242",
        "actual_question": "Two organ pipes, one open and one closed, have the same fundamental frequency. If the length of the open pipe is 60 cm, the length of the closed pipe is",
        "options": ["1) 30 cm", "2) 60 cm", "3) 120 cm", "4) 15 cm"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Waves: Open vs Closed Pipe",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_243",
        "actual_question": "A source of sound moves towards a stationary observer with speed v/4 (v = speed of sound). The apparent frequency heard by the observer is (f₀ = actual frequency)",
        "options": ["1) 4f₀/3", "2) 3f₀/4", "3) 5f₀/4", "4) 4f₀/5"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Waves: Doppler Effect Numerical",
        "difficulty_tag": "Difficult"
    },

    # ===== UNITS, DIMENSIONS, ERRORS =====
    {
        "question_id": "EAMCET_PHY_244",
        "actual_question": "The dimensional formula of pressure is",
        "options": ["1) [ML⁻¹T⁻²]", "2) [MLT⁻²]", "3) [ML²T⁻²]", "4) [ML⁻²T⁻²]"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Units & Dimensions: Dimensional Formula of Pressure",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_245",
        "actual_question": "If the percentage errors in the measurement of mass, length and time are 1%, 2% and 3% respectively, the percentage error in the measurement of force (F = ma) is",
        "options": ["1) 6%", "2) 8%", "3) 10%", "4) 12%"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Units & Dimensions: Error Propagation",
        "difficulty_tag": "Difficult"
    },

    # ===== EM WAVES =====
    {
        "question_id": "EAMCET_PHY_246",
        "actual_question": "Electromagnetic waves are produced by",
        "options": ["1) A static charge", "2) A charge moving with constant velocity", "3) An accelerated charge", "4) A stationary magnet"],
        "correct_answer": 3,
        "subject": "Physics",
        "topic": "Electromagnetic Waves: Production",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_247",
        "actual_question": "The electromagnetic wave with the highest frequency is",
        "options": ["1) Radio waves", "2) Microwaves", "3) X-rays", "4) Gamma rays"],
        "correct_answer": 4,
        "subject": "Physics",
        "topic": "Electromagnetic Waves: EM Spectrum",
        "difficulty_tag": "Medium"
    },

    # ===== FLUIDS =====
    {
        "question_id": "EAMCET_PHY_248",
        "actual_question": "Water flows through a pipe of cross-sectional area 10 cm² at 2 m/s. If the pipe narrows to 5 cm², the speed of water is",
        "options": ["1) 1 m/s", "2) 4 m/s", "3) 8 m/s", "4) 2 m/s"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Fluids: Equation of Continuity",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_249",
        "actual_question": "The velocity of efflux from a tank filled to height h is (Torricelli's theorem)",
        "options": ["1) √(gh)", "2) √(2gh)", "3) 2√(gh)", "4) gh"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Fluids: Torricelli's Theorem",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_250",
        "actual_question": "The terminal velocity of a sphere falling through a viscous liquid is proportional to",
        "options": ["1) Radius", "2) Radius²", "3) Radius³", "4) 1/Radius"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Fluids: Terminal Velocity",
        "difficulty_tag": "Medium"
    },

    # ===== ELASTICITY =====
    {
        "question_id": "EAMCET_PHY_251",
        "actual_question": "A steel wire of length 2 m and cross-sectional area 1 mm² is stretched by a force of 200 N. If Young's modulus of steel is 2 × 10¹¹ Pa, the elongation is",
        "options": ["1) 1 mm", "2) 2 mm", "3) 4 mm", "4) 0.5 mm"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Elasticity: Elongation Calculation",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_252",
        "actual_question": "Poisson's ratio is defined as the ratio of",
        "options": ["1) Longitudinal strain to lateral strain", "2) Lateral strain to longitudinal strain", "3) Stress to strain", "4) Strain to stress"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Elasticity: Poisson's Ratio",
        "difficulty_tag": "Medium"
    },

    # --- Heat Transfer ---
    {
        "question_id": "EAMCET_PHY_253",
        "actual_question": "According to Stefan's law, the total energy radiated by a black body per unit time is proportional to",
        "options": ["1) T", "2) T²", "3) T³", "4) T⁴"],
        "correct_answer": 4,
        "subject": "Physics",
        "topic": "Heat Transfer: Stefan's Law",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_254",
        "actual_question": "Newton's law of cooling is applicable when the temperature difference between body and surroundings is",
        "options": ["1) Very large", "2) Small", "3) Zero", "4) Infinite"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Heat Transfer: Newton's Law of Cooling",
        "difficulty_tag": "Medium"
    },

    # --- Magnetism ---
    {
        "question_id": "EAMCET_PHY_255",
        "actual_question": "A diamagnetic substance when placed in a magnetic field is",
        "options": ["1) Strongly attracted", "2) Weakly attracted", "3) Weakly repelled", "4) Strongly repelled"],
        "correct_answer": 3,
        "subject": "Physics",
        "topic": "Magnetism and Matter: Diamagnetic Substance",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_256",
        "actual_question": "The susceptibility of a ferromagnetic substance is",
        "options": ["1) Small and negative", "2) Small and positive", "3) Very large and positive", "4) Zero"],
        "correct_answer": 3,
        "subject": "Physics",
        "topic": "Magnetism and Matter: Ferromagnetic Susceptibility",
        "difficulty_tag": "Medium"
    },

    # ===== Additional numerical problems =====
    {
        "question_id": "EAMCET_PHY_257",
        "actual_question": "A 60 W bulb operates on 220 V AC. The resistance of the filament is approximately",
        "options": ["1) 807 Ω", "2) 403 Ω", "3) 3.67 Ω", "4) 60 Ω"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Current Electricity: Power and Resistance",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_258",
        "actual_question": "The de Broglie wavelength of an electron accelerated through 100 V is approximately",
        "options": ["1) 1.226 Å", "2) 12.26 Å", "3) 0.1226 Å", "4) 122.6 Å"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Dual Nature of Matter: Electron Wavelength",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_259",
        "actual_question": "The magnetic field inside a solenoid of n turns per unit length carrying current I is",
        "options": ["1) μ₀nI", "2) μ₀nI/2", "3) μ₀n²I", "4) μ₀I/n"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Moving Charges and Magnetism: Solenoid Field",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_260",
        "actual_question": "The angle of incidence at which the reflected ray is completely polarized is called",
        "options": ["1) Critical angle", "2) Brewster's angle", "3) Angle of refraction", "4) Angle of diffraction"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Wave Optics: Brewster's Angle",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_261",
        "actual_question": "An inductor of 2 H and a resistor of 10 Ω are connected in series to a 5 V DC source. The steady state current is",
        "options": ["1) 0.5 A", "2) 2.5 A", "3) 5 A", "4) 0 A"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Electromagnetic Induction: Inductor in DC Steady State",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_262",
        "actual_question": "In a nuclear reaction, the Q-value is positive when",
        "options": ["1) Energy is absorbed", "2) Energy is released", "3) Mass increases", "4) No energy change"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Nuclear Physics: Q-Value",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_263",
        "actual_question": "The minimum number of geostationary satellites needed to cover the entire earth is",
        "options": ["1) 2", "2) 3", "3) 4", "4) 6"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Gravitation: Geostationary Coverage",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_264",
        "actual_question": "Two bodies of masses m₁ and m₂ moving with velocities v₁ and v₂ undergo perfectly elastic head-on collision. The velocity of m₁ after collision is",
        "options": ["1) ((m₁−m₂)v₁ + 2m₂v₂)/(m₁+m₂)", "2) (m₁v₁ + m₂v₂)/(m₁+m₂)", "3) v₂", "4) v₁"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Work, Energy and Power: Elastic Collision Formula",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_265",
        "actual_question": "The moment of inertia of a thin uniform rod of mass M and length L about an axis through one end perpendicular to its length is",
        "options": ["1) ML²/12", "2) ML²/3", "3) ML²/2", "4) ML²"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Rotational Motion: Rod MOI About End",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_266",
        "actual_question": "A gas at pressure P is heated from 300 K to 600 K at constant volume. The new pressure is",
        "options": ["1) P", "2) 2P", "3) P/2", "4) 4P"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Kinetic Theory: Gay-Lussac's Law",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_267",
        "actual_question": "In photoelectric effect, the maximum kinetic energy of photoelectrons depends on",
        "options": ["1) Intensity of light", "2) Frequency of incident light", "3) Distance of source", "4) Area of metal surface"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Photoelectric Effect: KE Dependence",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_268",
        "actual_question": "The number of spectral lines emitted when an electron jumps from n=4 to ground state in hydrogen is",
        "options": ["1) 3", "2) 4", "3) 6", "4) 10"],
        "correct_answer": 3,
        "subject": "Physics",
        "topic": "Atoms: Spectral Lines",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_269",
        "actual_question": "The width of depletion region of a p-n junction increases with",
        "options": ["1) Forward bias", "2) Reverse bias", "3) Both biases", "4) Neither"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Semiconductor Devices: Depletion Width",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_270",
        "actual_question": "The resolving power of a telescope increases with",
        "options": ["1) Increasing focal length", "2) Increasing aperture", "3) Decreasing aperture", "4) Decreasing focal length"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Ray Optics: Resolving Power",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_271",
        "actual_question": "The energy stored in a capacitor of capacitance C charged to voltage V is",
        "options": ["1) CV", "2) CV²", "3) CV²/2", "4) C²V/2"],
        "correct_answer": 3,
        "subject": "Physics",
        "topic": "Electrostatics: Energy Stored Formula",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_272",
        "actual_question": "The displacement current was introduced by",
        "options": ["1) Faraday", "2) Ampere", "3) Maxwell", "4) Hertz"],
        "correct_answer": 3,
        "subject": "Physics",
        "topic": "Electromagnetic Waves: Displacement Current",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_273",
        "actual_question": "The coefficient of viscosity has the dimensions",
        "options": ["1) [ML⁻¹T⁻¹]", "2) [MLT⁻¹]", "3) [ML⁻¹T⁻²]", "4) [M⁻¹LT⁻¹]"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Fluids: Viscosity Dimensions",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_274",
        "actual_question": "When two tuning forks of frequencies 256 Hz and 260 Hz are sounded together, the number of beats per second is",
        "options": ["1) 2", "2) 4", "3) 516", "4) 8"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Waves: Beats Frequency",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_275",
        "actual_question": "The dimensional formula of gravitational constant G is",
        "options": ["1) [M⁻¹L³T⁻²]", "2) [ML³T⁻²]", "3) [M⁻¹L²T⁻²]", "4) [ML²T⁻²]"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Units & Dimensions: Gravitational Constant",
        "difficulty_tag": "Medium"
    },

    # ============================================================
    # CHEMISTRY — 100 Questions (CHEM_166 to CHEM_265)
    # Focus: HIGH-WEIGHTAGE EAMCET topics with gaps
    # ============================================================

    # ===== PHYSICAL CHEMISTRY (~40%) =====

    # --- Atomic Structure (high weightage) ---
    {
        "question_id": "EAMCET_CHEM_166",
        "actual_question": "The maximum number of electrons in a subshell with l = 3 is",
        "options": ["1) 6", "2) 10", "3) 14", "4) 18"],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "Atomic Structure: Subshell Capacity",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_167",
        "actual_question": "The number of radial nodes in a 3p orbital is",
        "options": ["1) 0", "2) 1", "3) 2", "4) 3"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Atomic Structure: Radial Nodes",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_CHEM_168",
        "actual_question": "The Aufbau order of filling of orbitals is based on",
        "options": ["1) (n+l) rule", "2) Hund's rule", "3) Pauli's principle", "4) Heisenberg principle"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Atomic Structure: Aufbau Principle",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_169",
        "actual_question": "The shape of a d-orbital is",
        "options": ["1) Spherical", "2) Dumbbell", "3) Double dumbbell (cloverleaf)", "4) Linear"],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "Atomic Structure: Orbital Shapes",
        "difficulty_tag": "Medium"
    },

    # --- Chemical Bonding (high weightage) ---
    {
        "question_id": "EAMCET_CHEM_170",
        "actual_question": "The number of lone pairs on the central atom in H₂O is",
        "options": ["1) 0", "2) 1", "3) 2", "4) 3"],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "Chemical Bonding: Lone Pairs in H₂O",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_171",
        "actual_question": "The bond angle in NH₃ is less than 109.5° because of",
        "options": ["1) sp³ hybridization", "2) Lone pair-bond pair repulsion", "3) High electronegativity of N", "4) Small size of H"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Chemical Bonding: VSEPR Bond Angle",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_172",
        "actual_question": "According to MOT, the bond order of O₂ is",
        "options": ["1) 1", "2) 1.5", "3) 2", "4) 3"],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "Chemical Bonding: MOT O₂ Bond Order",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_173",
        "actual_question": "Among NaCl, MgO, CaO, and KCl, the compound with highest lattice energy is",
        "options": ["1) NaCl", "2) MgO", "3) CaO", "4) KCl"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Chemical Bonding: Lattice Energy",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_CHEM_174",
        "actual_question": "The shape of BF₃ molecule is",
        "options": ["1) Tetrahedral", "2) Trigonal planar", "3) Pyramidal", "4) Linear"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Chemical Bonding: BF₃ Shape",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_175",
        "actual_question": "The type of hybridization in XeF₄ is",
        "options": ["1) sp³", "2) sp³d", "3) sp³d²", "4) dsp²"],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "Chemical Bonding: XeF₄ Hybridization",
        "difficulty_tag": "Difficult"
    },

    # --- Thermodynamics ---
    {
        "question_id": "EAMCET_CHEM_176",
        "actual_question": "The enthalpy change for an exothermic reaction is",
        "options": ["1) Positive", "2) Negative", "3) Zero", "4) Cannot be determined"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Thermodynamics: Exothermic ΔH",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_177",
        "actual_question": "According to Hess's law, the enthalpy of a reaction",
        "options": ["1) Depends on the path", "2) Is independent of the path", "3) Is always positive", "4) Is always negative"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Thermodynamics: Hess's Law",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_178",
        "actual_question": "The entropy change for the reaction H₂O(l) → H₂O(g) is",
        "options": ["1) Positive", "2) Negative", "3) Zero", "4) Cannot be determined"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Thermodynamics: Entropy of Vaporization",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_179",
        "actual_question": "A process is spontaneous at all temperatures when",
        "options": ["1) ΔH > 0, ΔS > 0", "2) ΔH < 0, ΔS > 0", "3) ΔH > 0, ΔS < 0", "4) ΔH < 0, ΔS < 0"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Thermodynamics: Spontaneity Criteria",
        "difficulty_tag": "Difficult"
    },

    # --- Chemical Equilibrium ---
    {
        "question_id": "EAMCET_CHEM_180",
        "actual_question": "For the reaction N₂ + 3H₂ ⇌ 2NH₃, the relation between Kp and Kc is",
        "options": ["1) Kp = Kc(RT)⁻²", "2) Kp = Kc(RT)²", "3) Kp = Kc", "4) Kp = Kc(RT)"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Chemical Equilibrium: Kp and Kc Relation",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_CHEM_181",
        "actual_question": "The degree of dissociation of a weak acid increases with",
        "options": ["1) Increase in concentration", "2) Decrease in concentration (dilution)", "3) Addition of strong acid", "4) Addition of its salt"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Ionic Equilibrium: Ostwald's Dilution Law",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_182",
        "actual_question": "A buffer solution can be prepared by mixing",
        "options": ["1) Strong acid + strong base", "2) Weak acid + its conjugate base", "3) Strong acid + weak base", "4) Two strong acids"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Ionic Equilibrium: Buffer Solutions",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_183",
        "actual_question": "The solubility product of AgCl is 1.8 × 10⁻¹⁰. The molar solubility of AgCl in water is",
        "options": ["1) 1.34 × 10⁻⁵ M", "2) 1.8 × 10⁻¹⁰ M", "3) 9 × 10⁻⁶ M", "4) 1.34 × 10⁻³ M"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Ionic Equilibrium: Solubility Product",
        "difficulty_tag": "Difficult"
    },

    # --- Electrochemistry ---
    {
        "question_id": "EAMCET_CHEM_184",
        "actual_question": "During electrolysis of molten NaCl, the product at cathode is",
        "options": ["1) Na", "2) Cl₂", "3) NaOH", "4) H₂"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Electrochemistry: Electrolysis Products",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_185",
        "actual_question": "The amount of substance deposited during electrolysis is given by Faraday's first law: m = ZIt. Here Z is the",
        "options": ["1) Atomic mass", "2) Electrochemical equivalent", "3) Equivalent weight", "4) Molar mass"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Electrochemistry: Faraday's First Law",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_186",
        "actual_question": "The molar conductivity of a strong electrolyte increases with dilution because",
        "options": ["1) More ions are produced", "2) Interionic attraction decreases", "3) Solvent increases", "4) Temperature increases"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Electrochemistry: Molar Conductivity",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_187",
        "actual_question": "The Nernst equation for a cell reaction is E = E° − (RT/nF) ln Q. At equilibrium, E equals",
        "options": ["1) E°", "2) 0", "3) RT/nF", "4) ∞"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Electrochemistry: Nernst Equation at Equilibrium",
        "difficulty_tag": "Difficult"
    },

    # --- Chemical Kinetics ---
    {
        "question_id": "EAMCET_CHEM_188",
        "actual_question": "For a zero order reaction, the half-life is",
        "options": ["1) [A₀]/2k", "2) 0.693/k", "3) 1/k[A₀]", "4) Independent of concentration"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Chemical Kinetics: Zero Order Half-Life",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_CHEM_189",
        "actual_question": "The unit of rate constant for a second order reaction is",
        "options": ["1) s⁻¹", "2) mol⁻¹ L s⁻¹", "3) mol L⁻¹ s⁻¹", "4) mol⁻² L² s⁻¹"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Chemical Kinetics: Unit of Rate Constant",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_190",
        "actual_question": "According to Arrhenius equation, the rate constant k increases with temperature because",
        "options": ["1) Activation energy decreases", "2) More molecules have energy ≥ Ea", "3) Frequency factor increases", "4) Concentration increases"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Chemical Kinetics: Arrhenius Equation",
        "difficulty_tag": "Medium"
    },

    # --- Solutions ---
    {
        "question_id": "EAMCET_CHEM_191",
        "actual_question": "The colligative property that depends on the number of solute particles is",
        "options": ["1) Boiling point elevation", "2) Freezing point depression", "3) Osmotic pressure", "4) All of these"],
        "correct_answer": 4,
        "subject": "Chemistry",
        "topic": "Solutions: Colligative Properties",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_192",
        "actual_question": "The osmotic pressure of a 0.1 M glucose solution at 27°C is (R = 0.082 L atm/mol K)",
        "options": ["1) 2.46 atm", "2) 24.6 atm", "3) 0.246 atm", "4) 1.23 atm"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Solutions: Osmotic Pressure Calculation",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_193",
        "actual_question": "An ideal solution obeys Raoult's law. An example of a nearly ideal solution is",
        "options": ["1) Ethanol-water", "2) Benzene-toluene", "3) Acetone-chloroform", "4) HCl-water"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Solutions: Ideal Solution Example",
        "difficulty_tag": "Medium"
    },

    # --- Solid State ---
    {
        "question_id": "EAMCET_CHEM_194",
        "actual_question": "The packing efficiency of FCC (face-centred cubic) structure is",
        "options": ["1) 52.4%", "2) 68%", "3) 74%", "4) 90.6%"],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "Solid State: FCC Packing Efficiency",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_195",
        "actual_question": "Schottky defect is observed in crystals where",
        "options": ["1) Cations and anions are of similar size", "2) Cations are much smaller than anions", "3) The crystal has metallic bonding", "4) The crystal is amorphous"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Solid State: Schottky Defect",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_196",
        "actual_question": "The number of atoms per unit cell in FCC is",
        "options": ["1) 1", "2) 2", "3) 4", "4) 8"],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "Solid State: FCC Atoms Per Unit Cell",
        "difficulty_tag": "Medium"
    },

    # ===== INORGANIC CHEMISTRY (~25%) =====

    # --- Periodic Table ---
    {
        "question_id": "EAMCET_CHEM_197",
        "actual_question": "Among the halogens, the element with highest electron affinity is",
        "options": ["1) F", "2) Cl", "3) Br", "4) I"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Periodic Table: Electron Affinity of Halogens",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_CHEM_198",
        "actual_question": "The correct order of electronegativity is",
        "options": ["1) F > O > N > C", "2) O > F > N > C", "3) F > N > O > C", "4) N > F > O > C"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Periodic Table: Electronegativity Order",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_199",
        "actual_question": "The atomic radii decrease across a period because",
        "options": ["1) Number of shells increase", "2) Effective nuclear charge increases", "3) Shielding effect increases", "4) Electron-electron repulsion increases"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Periodic Table: Atomic Radius Trend",
        "difficulty_tag": "Medium"
    },

    # --- p-Block Elements ---
    {
        "question_id": "EAMCET_CHEM_200",
        "actual_question": "The allotrope of carbon with layered structure and good electrical conductivity is",
        "options": ["1) Diamond", "2) Graphite", "3) Fullerene", "4) Carbon nanotube"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "p-Block Elements: Carbon Allotropes",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_201",
        "actual_question": "The oxide of nitrogen that is a brown gas is",
        "options": ["1) N₂O", "2) NO", "3) NO₂", "4) N₂O₅"],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "p-Block Elements: Nitrogen Oxides",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_202",
        "actual_question": "H₂SO₄ is manufactured by the contact process. The final step involves dissolving SO₃ in",
        "options": ["1) Water", "2) Dilute H₂SO₄", "3) Conc. H₂SO₄", "4) NaOH solution"],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "p-Block Elements: H₂SO₄ Manufacture",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_203",
        "actual_question": "Among the halogens, the most powerful oxidizing agent is",
        "options": ["1) F₂", "2) Cl₂", "3) Br₂", "4) I₂"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "p-Block Elements: Halogen Oxidizing Power",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_204",
        "actual_question": "The compound formed when PCl₅ reacts with water is",
        "options": ["1) POCl₃ + HCl", "2) H₃PO₄ + HCl", "3) PCl₃ + HOCl", "4) Both 1 and 2 depending on amount"],
        "correct_answer": 4,
        "subject": "Chemistry",
        "topic": "p-Block Elements: PCl₅ Hydrolysis",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_205",
        "actual_question": "Interhalogen compound with maximum atoms is",
        "options": ["1) ClF₃", "2) BrF₅", "3) IF₇", "4) ICl"],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "p-Block Elements: Interhalogen Compounds",
        "difficulty_tag": "Medium"
    },

    # --- d-Block Elements ---
    {
        "question_id": "EAMCET_CHEM_206",
        "actual_question": "Transition elements show variable oxidation states because of",
        "options": ["1) Small atomic size", "2) Incomplete d-orbitals", "3) High melting points", "4) High density"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "d-Block Elements: Variable Oxidation States",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_207",
        "actual_question": "The element with highest number of oxidation states in the first transition series is",
        "options": ["1) Ti", "2) Cr", "3) Mn", "4) Fe"],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "d-Block Elements: Maximum Oxidation States",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_208",
        "actual_question": "K₂Cr₂O₇ in acidic solution is a strong oxidizing agent. The Cr₂O₇²⁻ ion is reduced to",
        "options": ["1) Cr³⁺", "2) Cr²⁺", "3) CrO₄²⁻", "4) Cr⁶⁺"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "d-Block Elements: K₂Cr₂O₇ as Oxidizer",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_209",
        "actual_question": "The magnetic moment of a transition metal ion with 3 unpaired electrons is approximately",
        "options": ["1) 1.73 BM", "2) 2.83 BM", "3) 3.87 BM", "4) 4.90 BM"],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "d-Block Elements: Magnetic Moment Calculation",
        "difficulty_tag": "Difficult"
    },

    # --- Coordination Compounds ---
    {
        "question_id": "EAMCET_CHEM_210",
        "actual_question": "The IUPAC name of [Co(NH₃)₆]Cl₃ is",
        "options": ["1) Hexaamminecobalt(III) chloride", "2) Cobalt hexaammine chloride", "3) Trichlorohexaamminecobalt", "4) Hexaamminecobalt(II) chloride"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Coordination Compounds: IUPAC Nomenclature",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_211",
        "actual_question": "According to Crystal Field Theory, the colour of transition metal complexes is due to",
        "options": ["1) d-d transitions", "2) s-p transitions", "3) Charge transfer", "4) Fluorescence"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Coordination Compounds: CFT Colour",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_212",
        "actual_question": "The coordination number of Fe in [Fe(C₂O₄)₃]³⁻ is",
        "options": ["1) 3", "2) 4", "3) 6", "4) 8"],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "Coordination Compounds: Coordination Number with Bidentate",
        "difficulty_tag": "Difficult"
    },

    # --- f-Block Elements ---
    {
        "question_id": "EAMCET_CHEM_213",
        "actual_question": "Lanthanide contraction is caused by",
        "options": ["1) Poor shielding by 4f electrons", "2) Increase in atomic number", "3) Increase in nuclear charge only", "4) Filling of 5d orbitals"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "f-Block Elements: Lanthanide Contraction",
        "difficulty_tag": "Medium"
    },

    # --- Metallurgy ---
    {
        "question_id": "EAMCET_CHEM_214",
        "actual_question": "The process of removing gangue from ore is called",
        "options": ["1) Smelting", "2) Concentration", "3) Calcination", "4) Roasting"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Metallurgy: Concentration of Ore",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_215",
        "actual_question": "Copper is extracted from copper pyrites (CuFeS₂) by",
        "options": ["1) Electrolytic reduction", "2) Carbon reduction", "3) Self-reduction", "4) Hydrogen reduction"],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "Metallurgy: Copper Extraction",
        "difficulty_tag": "Medium"
    },

    # ===== ORGANIC CHEMISTRY (~35%) =====

    # --- IUPAC Nomenclature ---
    {
        "question_id": "EAMCET_CHEM_216",
        "actual_question": "The IUPAC name of CH₃CH(OH)CH₂CH₃ is",
        "options": ["1) 2-Butanol", "2) 1-Butanol", "3) 2-Propanol", "4) sec-Butyl alcohol"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Organic Chemistry: IUPAC Naming of Alcohols",
        "difficulty_tag": "Medium"
    },

    # --- Hydrocarbons ---
    {
        "question_id": "EAMCET_CHEM_217",
        "actual_question": "Markovnikov's rule is applicable to the addition of HBr to",
        "options": ["1) Ethene", "2) Propene", "3) Ethyne", "4) Methane"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Hydrocarbons: Markovnikov's Rule",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_218",
        "actual_question": "Anti-Markovnikov addition of HBr occurs in the presence of",
        "options": ["1) AlCl₃", "2) Peroxide", "3) H₂SO₄", "4) FeBr₃"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Hydrocarbons: Anti-Markovnikov Addition",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_219",
        "actual_question": "The most stable carbocation is",
        "options": ["1) CH₃⁺", "2) (CH₃)₂CH⁺", "3) (CH₃)₃C⁺", "4) C₂H₅⁺"],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "Hydrocarbons: Carbocation Stability",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_220",
        "actual_question": "Benzene undergoes electrophilic substitution rather than addition because of",
        "options": ["1) σ bonds", "2) Resonance stabilization of the ring", "3) Sp² hybridization", "4) Planar structure"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Hydrocarbons: Benzene Reactivity",
        "difficulty_tag": "Medium"
    },

    # --- Alcohols, Phenols, Ethers ---
    {
        "question_id": "EAMCET_CHEM_221",
        "actual_question": "The order of acidic strength of alcohols is",
        "options": ["1) 1° > 2° > 3°", "2) 3° > 2° > 1°", "3) 2° > 1° > 3°", "4) All equal"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Alcohols: Acidic Strength Order",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_222",
        "actual_question": "Lucas test is used to distinguish between",
        "options": ["1) Aldehydes and ketones", "2) Primary, secondary and tertiary alcohols", "3) Amines", "4) Carboxylic acids"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Alcohols: Lucas Test",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_223",
        "actual_question": "Phenol is more acidic than ethanol because",
        "options": ["1) Phenol has higher molecular weight", "2) Phenoxide ion is stabilized by resonance", "3) Phenol is a liquid", "4) Ethanol forms hydrogen bonds"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Alcohols: Phenol vs Ethanol Acidity",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_224",
        "actual_question": "Williamson ether synthesis involves reaction of",
        "options": ["1) Alcohol with acid", "2) Alkoxide with alkyl halide", "3) Grignard reagent with ether", "4) Alcohol with alcohol"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Ethers: Williamson Synthesis",
        "difficulty_tag": "Medium"
    },

    # --- Aldehydes & Ketones (high weightage) ---
    {
        "question_id": "EAMCET_CHEM_225",
        "actual_question": "Aldol condensation is given by aldehydes/ketones having",
        "options": ["1) No hydrogen", "2) α-hydrogen", "3) β-hydrogen", "4) Only ketones"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Aldehydes & Ketones: Aldol Condensation",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_226",
        "actual_question": "Clemmensen reduction of a ketone gives",
        "options": ["1) Alcohol", "2) Alkane", "3) Alkene", "4) Carboxylic acid"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Aldehydes & Ketones: Clemmensen Reduction",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_227",
        "actual_question": "The reagent used to distinguish aldehydes from ketones is",
        "options": ["1) Grignard reagent", "2) Fehling's solution", "3) NaOH", "4) HCl"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Aldehydes & Ketones: Fehling's Test",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_228",
        "actual_question": "The product of Wolff-Kishner reduction of acetone is",
        "options": ["1) Propanol", "2) Propane", "3) Propene", "4) Acetic acid"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Aldehydes & Ketones: Wolff-Kishner Reduction",
        "difficulty_tag": "Medium"
    },

    # --- Carboxylic Acids & Derivatives ---
    {
        "question_id": "EAMCET_CHEM_229",
        "actual_question": "The reaction of carboxylic acid with alcohol in the presence of acid catalyst produces",
        "options": ["1) Ether", "2) Ester", "3) Anhydride", "4) Amide"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Carboxylic Acids: Esterification",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_230",
        "actual_question": "Hell-Volhard-Zelinsky reaction is used for α-halogenation of",
        "options": ["1) Alcohols", "2) Carboxylic acids", "3) Aldehydes", "4) Ketones"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Carboxylic Acids: HVZ Reaction",
        "difficulty_tag": "Medium"
    },

    # --- Amines (important for EAMCET) ---
    {
        "question_id": "EAMCET_CHEM_231",
        "actual_question": "When aniline is treated with NaNO₂ + HCl at 0-5°C, the product is",
        "options": ["1) Phenol", "2) Benzenediazonium chloride", "3) Nitrobenzene", "4) Azobenzene"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Amines: Diazotization",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_232",
        "actual_question": "Carbylamine test is given by",
        "options": ["1) Primary amines only", "2) Secondary amines only", "3) Tertiary amines only", "4) All amines"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Amines: Carbylamine Test",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_233",
        "actual_question": "Gabriel phthalimide synthesis is used to prepare",
        "options": ["1) Primary aromatic amines", "2) Primary aliphatic amines", "3) Secondary amines", "4) Tertiary amines"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Amines: Gabriel Synthesis",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_CHEM_234",
        "actual_question": "Aniline does not undergo Friedel-Crafts reaction because",
        "options": ["1) It is a weak base", "2) The −NH₂ group gets protonated in Lewis acid", "3) It is not aromatic", "4) It is insoluble"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Amines: Aniline and Friedel-Crafts",
        "difficulty_tag": "Difficult"
    },

    # --- Haloalkanes & Haloarenes ---
    {
        "question_id": "EAMCET_CHEM_235",
        "actual_question": "The order of reactivity of hydrogen halides towards addition to alkenes is",
        "options": ["1) HI > HBr > HCl > HF", "2) HF > HCl > HBr > HI", "3) HCl > HBr > HI > HF", "4) All equal"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Haloalkanes: Reactivity of HX",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_236",
        "actual_question": "Grignard reagent reacts with formaldehyde to give",
        "options": ["1) Primary alcohol", "2) Secondary alcohol", "3) Tertiary alcohol", "4) Aldehyde"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Haloalkanes: Grignard with HCHO",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_237",
        "actual_question": "Chlorobenzene is less reactive towards nucleophilic substitution than chloroethane because",
        "options": ["1) C−Cl bond in chlorobenzene is longer", "2) C−Cl bond in chlorobenzene is stronger due to resonance", "3) Chlorobenzene is more polar", "4) Chloroethane is more stable"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Haloarenes: Low Reactivity of Aryl Halides",
        "difficulty_tag": "Medium"
    },

    # --- Isomerism ---
    {
        "question_id": "EAMCET_CHEM_238",
        "actual_question": "The type of isomerism shown by [Co(NH₃)₅Br]SO₄ and [Co(NH₃)₅SO₄]Br is",
        "options": ["1) Geometrical", "2) Optical", "3) Ionization", "4) Linkage"],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "Coordination Compounds: Ionization Isomerism",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_239",
        "actual_question": "The number of geometrical isomers of 2-butene is",
        "options": ["1) 0", "2) 2", "3) 3", "4) 4"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Organic Chemistry: Geometrical Isomerism of Alkenes",
        "difficulty_tag": "Medium"
    },

    # --- Biomolecules ---
    {
        "question_id": "EAMCET_CHEM_240",
        "actual_question": "DNA contains the sugar",
        "options": ["1) Ribose", "2) Deoxyribose", "3) Glucose", "4) Fructose"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Biomolecules: DNA Sugar",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_241",
        "actual_question": "Essential amino acids are those which",
        "options": ["1) Are not needed by the body", "2) Cannot be synthesized by the body", "3) Are present in all proteins", "4) Have amino group at α-position"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Biomolecules: Essential Amino Acids",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_242",
        "actual_question": "The vitamin whose deficiency causes scurvy is",
        "options": ["1) Vitamin A", "2) Vitamin B", "3) Vitamin C", "4) Vitamin D"],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "Biomolecules: Vitamin C Deficiency",
        "difficulty_tag": "Medium"
    },

    # --- Polymers ---
    {
        "question_id": "EAMCET_CHEM_243",
        "actual_question": "Bakelite is a polymer of phenol and",
        "options": ["1) Urea", "2) Formaldehyde", "3) Acetaldehyde", "4) Melamine"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Polymers: Bakelite",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_244",
        "actual_question": "Natural rubber is a polymer of",
        "options": ["1) Chloroprene", "2) Isoprene", "3) Styrene", "4) Butadiene"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Polymers: Natural Rubber",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_245",
        "actual_question": "PET (polyethylene terephthalate) is an example of",
        "options": ["1) Addition polymer", "2) Condensation polymer", "3) Copolymer", "4) Homopolymer"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Polymers: PET Type",
        "difficulty_tag": "Medium"
    },

    # --- Chemistry in Everyday Life ---
    {
        "question_id": "EAMCET_CHEM_246",
        "actual_question": "Aspirin is chemically known as",
        "options": ["1) Salicylic acid", "2) Acetyl salicylic acid", "3) Benzoic acid", "4) Para-aminophenol"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Chemistry in Everyday Life: Aspirin",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_247",
        "actual_question": "Soap is a sodium or potassium salt of",
        "options": ["1) Mineral acid", "2) Long chain fatty acid", "3) Amino acid", "4) Carbonic acid"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Chemistry in Everyday Life: Soaps",
        "difficulty_tag": "Medium"
    },

    # --- Surface Chemistry ---
    {
        "question_id": "EAMCET_CHEM_248",
        "actual_question": "Tyndall effect is shown by",
        "options": ["1) True solutions", "2) Colloidal solutions", "3) Suspensions", "4) Both 2 and 3"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Surface Chemistry: Tyndall Effect",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_249",
        "actual_question": "Brownian motion in colloidal solutions is caused by",
        "options": ["1) Gravitational force", "2) Unequal bombardment of solvent molecules", "3) Electric charge", "4) Surface tension"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Surface Chemistry: Brownian Motion",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_250",
        "actual_question": "An emulsifier is a substance that",
        "options": ["1) Breaks an emulsion", "2) Stabilizes an emulsion", "3) Creates a suspension", "4) Dissolves a colloid"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Surface Chemistry: Emulsifiers",
        "difficulty_tag": "Medium"
    },

    # --- Redox & Stoichiometry ---
    {
        "question_id": "EAMCET_CHEM_251",
        "actual_question": "In the reaction MnO₄⁻ + 8H⁺ + 5e⁻ → Mn²⁺ + 4H₂O, the change in oxidation state of Mn is",
        "options": ["1) +7 to +2", "2) +7 to +4", "3) +4 to +2", "4) +7 to 0"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Redox Reactions: MnO₄⁻ Reduction",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_252",
        "actual_question": "The number of moles of KMnO₄ required to oxidize 5 moles of Fe²⁺ in acidic medium is",
        "options": ["1) 1", "2) 5", "3) 2", "4) 3"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Redox Reactions: KMnO₄ Stoichiometry",
        "difficulty_tag": "Difficult"
    },

    # --- Hydrogen ---
    {
        "question_id": "EAMCET_CHEM_253",
        "actual_question": "Heavy water is",
        "options": ["1) Water with dissolved salts", "2) D₂O", "3) Water at 4°C", "4) H₂O₂"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Hydrogen: Heavy Water",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_254",
        "actual_question": "H₂O₂ acts as both oxidizing and reducing agent. This is because the oxidation state of oxygen in H₂O₂ is",
        "options": ["1) 0", "2) −2", "3) −1", "4) +1"],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "Hydrogen: H₂O₂ Properties",
        "difficulty_tag": "Medium"
    },

    # --- s-Block ---
    {
        "question_id": "EAMCET_CHEM_255",
        "actual_question": "The element that imparts crimson red colour to the flame is",
        "options": ["1) Na", "2) K", "3) Sr", "4) Ba"],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "s-Block Elements: Flame Test",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_256",
        "actual_question": "Plaster of Paris is chemically",
        "options": ["1) CaSO₄⋅2H₂O", "2) CaSO₄⋅½H₂O", "3) CaSO₄", "4) Ca(OH)₂"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "s-Block Elements: Plaster of Paris",
        "difficulty_tag": "Medium"
    },

    # --- More Organic Named Reactions ---
    {
        "question_id": "EAMCET_CHEM_257",
        "actual_question": "Kolbe's reaction is used to prepare",
        "options": ["1) Phenol", "2) Salicylic acid", "3) Aniline", "4) Benzoic acid"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Organic Chemistry: Kolbe's Reaction",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_258",
        "actual_question": "Reimer-Tiemann reaction of phenol gives",
        "options": ["1) Salicylaldehyde", "2) Benzoic acid", "3) Salicylic acid", "4) Benzaldehyde"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Organic Chemistry: Reimer-Tiemann Reaction",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_259",
        "actual_question": "Sandmeyer reaction involves the replacement of the diazo group by",
        "options": ["1) −OH", "2) −Cl, −Br, or −CN", "3) −NH₂", "4) −NO₂"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Organic Chemistry: Sandmeyer Reaction",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_260",
        "actual_question": "Hofmann bromamide degradation converts an amide to",
        "options": ["1) An amine with same C atoms", "2) An amine with one less C atom", "3) An amine with one more C atom", "4) A carboxylic acid"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Organic Chemistry: Hofmann Degradation",
        "difficulty_tag": "Difficult"
    },

    # --- More Electrochemistry numericals ---
    {
        "question_id": "EAMCET_CHEM_261",
        "actual_question": "The EMF of a Daniel cell (Zn|Zn²⁺||Cu²⁺|Cu) with E°(Zn²⁺/Zn) = −0.76 V and E°(Cu²⁺/Cu) = +0.34 V is",
        "options": ["1) 0.42 V", "2) 1.10 V", "3) −1.10 V", "4) 0.76 V"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Electrochemistry: EMF of Daniel Cell",
        "difficulty_tag": "Medium"
    },

    # --- Environmental Chemistry ---
    {
        "question_id": "EAMCET_CHEM_262",
        "actual_question": "Biochemical Oxygen Demand (BOD) measures",
        "options": ["1) Industrial waste", "2) Organic matter in water", "3) Dissolved oxygen", "4) pH of water"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Environmental Chemistry: BOD",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_263",
        "actual_question": "Acid rain is mainly caused by",
        "options": ["1) CO₂ and CO", "2) SO₂ and NOₓ", "3) CH₄ and O₃", "4) H₂S and NH₃"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Environmental Chemistry: Acid Rain",
        "difficulty_tag": "Medium"
    },

    # --- Additional important questions ---
    {
        "question_id": "EAMCET_CHEM_264",
        "actual_question": "The hybridization of carbon in ethene (C₂H₄) is",
        "options": ["1) sp", "2) sp²", "3) sp³", "4) sp³d"],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Chemical Bonding: Ethene Hybridization",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_265",
        "actual_question": "Which of the following has the highest dipole moment?",
        "options": ["1) CHCl₃", "2) CCl₄", "3) CH₂Cl₂", "4) CH₃Cl"],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "Chemical Bonding: Dipole Moment Comparison",
        "difficulty_tag": "Difficult"
    },
]


def upload():
    print(f"Uploading {len(questions)} questions...")
    success = 0
    failed = 0
    subject_counts = {}
    for q in questions:
        try:
            supabase.from_("golden_questions").upsert(q, on_conflict="question_id").execute()
            s = q["subject"]
            subject_counts[s] = subject_counts.get(s, 0) + 1
            print(f"  ✓ {q['question_id']} — [{q['difficulty_tag']}] {q['topic']}")
            success += 1
        except Exception as e:
            print(f"  ✗ {q['question_id']} FAILED: {e}")
            failed += 1

    print(f"\nDone: {success} uploaded, {failed} failed.")
    print(f"Subject breakdown: {subject_counts}")

if __name__ == "__main__":
    upload()
