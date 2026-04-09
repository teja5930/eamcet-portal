from supabase import create_client, Client

SUPABASE_URL = "https://ucipqjzpoaovpjjnopfb.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InVjaXBxanpwb2FvdnBqam5vcGZiIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NzU1MjA5NzAsImV4cCI6MjA5MTA5Njk3MH0.TNCNd2fcCFxCCzvu2rPVtsEXmZIeZvHDH3z9L_7lz1I"

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

questions = [
    {
        "question_id": "EAMCET_PHY_016",
        "actual_question": "A projectile is fired at an angle of 60° with the horizontal with an initial velocity of 40 m/s. The time of flight is (g = 10 m/s²)",
        "options": ["1) 4√3 s", "2) 2√3 s", "3) 4 s", "4) 8 s"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Kinematics: Projectile Motion",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_017",
        "actual_question": "Two bodies of masses 4 kg and 6 kg are connected by a light string passing over a frictionless pulley. The acceleration of the system is (g = 10 m/s²)",
        "options": ["1) 1 m/s²", "2) 2 m/s²", "3) 5 m/s²", "4) 10 m/s²"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Laws of Motion: Atwood Machine",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_018",
        "actual_question": "A body of mass 2 kg is moving with a velocity of 10 m/s. A force is applied for 5 seconds and the velocity becomes 20 m/s. The force applied is",
        "options": ["1) 2 N", "2) 4 N", "3) 10 N", "4) 20 N"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Laws of Motion: Impulse and Momentum",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_019",
        "actual_question": "A block of mass 10 kg is placed on a rough inclined plane of inclination 30°. If the coefficient of friction is 1/√3, the acceleration of the block is (g = 10 m/s²)",
        "options": ["1) 0 m/s²", "2) 2 m/s²", "3) 5 m/s²", "4) 10 m/s²"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Laws of Motion: Friction on Inclined Plane",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_020",
        "actual_question": "The work done by a force F = (3î + 4ĵ) N in displacing a body through d = (4î + 3ĵ) m is",
        "options": ["1) 7 J", "2) 24 J", "3) 25 J", "4) 12 J"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Work, Energy and Power: Work Done by Force",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_021",
        "actual_question": "A body of mass 5 kg falls from a height of 20 m. Its kinetic energy just before hitting the ground is (g = 10 m/s²)",
        "options": ["1) 500 J", "2) 1000 J", "3) 100 J", "4) 200 J"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Work, Energy and Power: Conservation of Energy",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_022",
        "actual_question": "A spring of force constant 200 N/m is compressed by 0.1 m. The potential energy stored in the spring is",
        "options": ["1) 0.5 J", "2) 1 J", "3) 2 J", "4) 10 J"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Work, Energy and Power: Spring Potential Energy",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_023",
        "actual_question": "Two balls of masses m and 2m undergo a head-on elastic collision. If the ball of mass 2m is at rest initially, the fraction of kinetic energy transferred to the heavier ball is",
        "options": ["1) 1/9", "2) 8/9", "3) 4/9", "4) 5/9"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Work, Energy and Power: Elastic Collision",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_024",
        "actual_question": "The moment of inertia of a solid sphere of mass M and radius R about its diameter is",
        "options": ["1) 2MR²/5", "2) MR²/2", "3) 2MR²/3", "4) MR²"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Rotational Motion: Moment of Inertia",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_025",
        "actual_question": "A solid cylinder rolls down an inclined plane without slipping. The ratio of translational kinetic energy to rotational kinetic energy is",
        "options": ["1) 1:1", "2) 2:1", "3) 3:1", "4) 1:2"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Rotational Motion: Rolling Motion",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_026",
        "actual_question": "The angular momentum of a body is 20 kg⋅m²/s and its rotational kinetic energy is 100 J. The angular velocity is",
        "options": ["1) 5 rad/s", "2) 10 rad/s", "3) 20 rad/s", "4) 2 rad/s"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Rotational Motion: Angular Momentum",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_027",
        "actual_question": "The escape velocity from the surface of a planet of mass M and radius R is",
        "options": ["1) √(GM/R)", "2) √(2GM/R)", "3) √(GM/2R)", "4) 2√(GM/R)"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Gravitation: Escape Velocity",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_028",
        "actual_question": "If the radius of Earth shrinks by 2% while mass remains constant, the acceleration due to gravity on its surface would",
        "options": ["1) Decrease by 4%", "2) Increase by 4%", "3) Decrease by 2%", "4) Increase by 2%"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Gravitation: Variation of g",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_029",
        "actual_question": "A satellite is revolving around the Earth at a height equal to the radius of Earth. Its orbital velocity is (R = radius of Earth, g = acceleration due to gravity)",
        "options": ["1) √(gR)", "2) √(gR/2)", "3) √(2gR)", "4) √(gR/4)"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Gravitation: Orbital Velocity",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_030",
        "actual_question": "The time period of a geostationary satellite is",
        "options": ["1) 12 hours", "2) 24 hours", "3) 48 hours", "4) 6 hours"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Gravitation: Geostationary Satellite",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_031",
        "actual_question": "A wire of length L and radius r is stretched by a force F. If the Young's modulus is Y, the extension produced is",
        "options": ["1) FL/(πr²Y)", "2) FY/(πr²L)", "3) πr²Y/(FL)", "4) FL/(2πr²Y)"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Mechanical Properties of Solids: Young's Modulus",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_032",
        "actual_question": "The bulk modulus of a gas at constant temperature is equal to",
        "options": ["1) Its density", "2) Its pressure", "3) Its volume", "4) Its temperature"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Mechanical Properties of Solids: Bulk Modulus",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_033",
        "actual_question": "Two wires of the same material have lengths in the ratio 1:2 and radii in the ratio 2:1. If they are stretched by equal forces, the ratio of their extensions is",
        "options": ["1) 1:8", "2) 1:4", "3) 8:1", "4) 4:1"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Mechanical Properties of Solids: Elasticity",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_034",
        "actual_question": "Water rises to a height of 10 cm in a capillary tube of radius 0.1 mm. The height to which water will rise in a tube of radius 0.05 mm is",
        "options": ["1) 5 cm", "2) 10 cm", "3) 15 cm", "4) 20 cm"],
        "correct_answer": 4,
        "subject": "Physics",
        "topic": "Mechanical Properties of Fluids: Capillarity",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_035",
        "actual_question": "A hydraulic lift has pistons of cross-sectional areas 5 cm² and 500 cm². A force of 10 N is applied on the smaller piston. The maximum weight that can be lifted is",
        "options": ["1) 100 N", "2) 500 N", "3) 1000 N", "4) 5000 N"],
        "correct_answer": 3,
        "subject": "Physics",
        "topic": "Mechanical Properties of Fluids: Pascal's Law",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_036",
        "actual_question": "The velocity of efflux from a hole at the bottom of a tank filled to a height h is (assuming the hole is small)",
        "options": ["1) √(gh)", "2) √(2gh)", "3) 2√(gh)", "4) √(gh/2)"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Mechanical Properties of Fluids: Bernoulli's Theorem",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_037",
        "actual_question": "Three moles of an ideal gas at 300 K are isothermally expanded to twice its original volume. The work done by the gas is (R = 8.314 J/mol⋅K)",
        "options": ["1) 5188 J", "2) 1728 J", "3) 3456 J", "4) 5178 J"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Thermodynamics: Isothermal Process",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_038",
        "actual_question": "In an adiabatic process, the relation between T and V for an ideal gas is (γ = ratio of specific heats)",
        "options": ["1) TV^(γ-1) = constant", "2) TV^γ = constant", "3) T^γ V = constant", "4) TV = constant"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Thermodynamics: Adiabatic Process",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_039",
        "actual_question": "The efficiency of a Carnot engine working between temperatures 500 K and 300 K is",
        "options": ["1) 20%", "2) 40%", "3) 60%", "4) 80%"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Thermodynamics: Carnot Engine",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_040",
        "actual_question": "An ideal gas undergoes a cyclic process ABCA. If heat absorbed during AB is 500 J and work done on the gas during BC is 200 J, and the process CA is adiabatic with work done by gas 100 J, the work done during AB is",
        "options": ["1) 200 J", "2) 300 J", "3) 100 J", "4) 400 J"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Thermodynamics: Cyclic Process",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_041",
        "actual_question": "The rms velocity of gas molecules at temperature T is v. If the temperature is increased to 4T, the rms velocity becomes",
        "options": ["1) v/2", "2) v", "3) 2v", "4) 4v"],
        "correct_answer": 3,
        "subject": "Physics",
        "topic": "Kinetic Theory of Gases: RMS Velocity",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_042",
        "actual_question": "The mean free path of a gas molecule is inversely proportional to",
        "options": ["1) Number density of molecules", "2) Temperature", "3) Mass of molecule", "4) Velocity of molecule"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Kinetic Theory of Gases: Mean Free Path",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_043",
        "actual_question": "The degrees of freedom for a diatomic gas molecule at moderate temperature is",
        "options": ["1) 3", "2) 5", "3) 6", "4) 7"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Kinetic Theory of Gases: Degrees of Freedom",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_044",
        "actual_question": "A simple pendulum has time period T. If its length is increased by 44%, the new time period is",
        "options": ["1) 1.2T", "2) 1.44T", "3) T√1.44", "4) T/1.2"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Oscillations: Simple Pendulum",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_045",
        "actual_question": "A mass m is attached to a spring of force constant k. If the mass is displaced by x from its mean position, the maximum velocity of the mass is",
        "options": ["1) x√(k/m)", "2) x√(m/k)", "3) (k/m)x²", "4) x²√(k/m)"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Oscillations: SHM",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_046",
        "actual_question": "Two SHMs are represented by y₁ = 5sin(4πt) and y₂ = 5√3 cos(4πt). The amplitude of the resultant SHM is",
        "options": ["1) 5 cm", "2) 10 cm", "3) 5√3 cm", "4) 15 cm"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Oscillations: Superposition of SHM",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_047",
        "actual_question": "A standing wave is set up in a string. The distance between two consecutive nodes is 0.5 m. The wavelength is",
        "options": ["1) 0.25 m", "2) 0.5 m", "3) 1 m", "4) 2 m"],
        "correct_answer": 3,
        "subject": "Physics",
        "topic": "Waves: Standing Waves",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_048",
        "actual_question": "A source of sound emitting a frequency of 500 Hz moves towards a stationary observer with a speed of 34 m/s. The apparent frequency heard by the observer is (velocity of sound = 340 m/s)",
        "options": ["1) 550 Hz", "2) 460 Hz", "3) 556 Hz", "4) 450 Hz"],
        "correct_answer": 3,
        "subject": "Physics",
        "topic": "Waves: Doppler Effect",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_049",
        "actual_question": "The frequency of the third harmonic of a pipe closed at one end of length 0.85 m is (velocity of sound = 340 m/s)",
        "options": ["1) 100 Hz", "2) 200 Hz", "3) 300 Hz", "4) 400 Hz"],
        "correct_answer": 3,
        "subject": "Physics",
        "topic": "Waves: Organ Pipes",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_050",
        "actual_question": "Two tuning forks of frequencies 256 Hz and 260 Hz are sounded together. The number of beats produced per second is",
        "options": ["1) 2", "2) 4", "3) 8", "4) 516"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Waves: Beats",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_051",
        "actual_question": "A ray of light passes from a medium of refractive index √2 into a medium of refractive index 1. The critical angle is",
        "options": ["1) 30°", "2) 45°", "3) 60°", "4) 90°"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Ray Optics: Total Internal Reflection",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_052",
        "actual_question": "A convex lens of focal length 20 cm forms a real image at 60 cm from the lens. The object distance is",
        "options": ["1) 20 cm", "2) 30 cm", "3) 40 cm", "4) 15 cm"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Ray Optics: Thin Lens Formula",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_053",
        "actual_question": "Two thin lenses of focal lengths 10 cm and -5 cm are placed in contact. The power of the combination is",
        "options": ["1) +10 D", "2) -10 D", "3) +5 D", "4) -5 D"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Ray Optics: Combination of Lenses",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_054",
        "actual_question": "A prism of angle 60° has a refractive index of √2. The angle of minimum deviation is",
        "options": ["1) 30°", "2) 45°", "3) 60°", "4) 90°"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Ray Optics: Prism",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_055",
        "actual_question": "In Young's double slit experiment, the fringe width is 0.5 mm. If the distance between the slits is halved and the distance of the screen from the slits is doubled, the fringe width becomes",
        "options": ["1) 0.5 mm", "2) 1 mm", "3) 2 mm", "4) 0.25 mm"],
        "correct_answer": 3,
        "subject": "Physics",
        "topic": "Wave Optics: Young's Double Slit",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_056",
        "actual_question": "In a single slit diffraction experiment, the width of the central maximum is twice the width of the secondary maxima when",
        "options": ["1) Slit width equals wavelength", "2) Slit width is much greater than wavelength", "3) Always true", "4) Never true"],
        "correct_answer": 3,
        "subject": "Physics",
        "topic": "Wave Optics: Single Slit Diffraction",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_057",
        "actual_question": "The electric field at a distance r from an infinitely long line charge with linear charge density λ is",
        "options": ["1) λ/(2πε₀r)", "2) λ/(4πε₀r²)", "3) λ/(2πε₀r²)", "4) λ/(4πε₀r)"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Electrostatics: Gauss's Law",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_058",
        "actual_question": "Two charges of +4 μC and -4 μC are placed 20 cm apart. The electric potential at the midpoint of the line joining them is",
        "options": ["1) 3.6 × 10⁵ V", "2) 0 V", "3) 7.2 × 10⁵ V", "4) 1.8 × 10⁵ V"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Electrostatics: Electric Potential",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_059",
        "actual_question": "A parallel plate capacitor of capacitance C is charged to a potential V. If a dielectric of constant K is inserted between the plates, the new potential is",
        "options": ["1) KV", "2) V/K", "3) V", "4) K²V"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Electrostatics: Capacitors with Dielectrics",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_060",
        "actual_question": "Three capacitors of 2 μF, 3 μF and 6 μF are connected in series. The equivalent capacitance is",
        "options": ["1) 11 μF", "2) 1 μF", "3) 0.5 μF", "4) 6 μF"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Electrostatics: Capacitors in Series",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_061",
        "actual_question": "The energy stored in a capacitor of capacitance 10 μF charged to 100 V is",
        "options": ["1) 0.05 J", "2) 0.5 J", "3) 5 J", "4) 0.005 J"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Electrostatics: Energy in Capacitor",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_062",
        "actual_question": "Five resistors of 10 Ω each are connected in a Wheatstone bridge configuration with one in the galvanometer arm. The equivalent resistance between the two terminals is",
        "options": ["1) 10 Ω", "2) 5 Ω", "3) 2 Ω", "4) 20 Ω"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Current Electricity: Wheatstone Bridge",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_063",
        "actual_question": "A wire of resistance 12 Ω is bent in the form of a circle. The effective resistance between two points at the ends of a diameter is",
        "options": ["1) 12 Ω", "2) 6 Ω", "3) 3 Ω", "4) 24 Ω"],
        "correct_answer": 3,
        "subject": "Physics",
        "topic": "Current Electricity: Resistance Networks",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_064",
        "actual_question": "The drift velocity of electrons in a copper wire carrying a current of 1 A with cross-sectional area 10⁻⁶ m² and free electron density 8 × 10²⁸ m⁻³ is approximately",
        "options": ["1) 7.8 × 10⁻⁵ m/s", "2) 7.8 × 10⁻² m/s", "3) 7.8 × 10⁻⁴ m/s", "4) 7.8 × 10⁻³ m/s"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Current Electricity: Drift Velocity",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_065",
        "actual_question": "In a meter bridge experiment, the null point is obtained at 40 cm from one end. If the resistance in the left gap is 4 Ω, the unknown resistance is",
        "options": ["1) 4 Ω", "2) 6 Ω", "3) 8 Ω", "4) 10 Ω"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Current Electricity: Meter Bridge",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_066",
        "actual_question": "A galvanometer of resistance 50 Ω gives full scale deflection for a current of 1 mA. The shunt resistance required to convert it into an ammeter of range 5 A is approximately",
        "options": ["1) 0.01 Ω", "2) 0.1 Ω", "3) 1 Ω", "4) 10 Ω"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Current Electricity: Galvanometer Conversion",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_067",
        "actual_question": "Two cells of EMFs 2V and 4V with internal resistances 1 Ω and 2 Ω respectively are connected in parallel. The equivalent EMF is",
        "options": ["1) 3 V", "2) 8/3 V", "3) 6 V", "4) 2 V"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Current Electricity: Cells in Parallel",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_068",
        "actual_question": "A charged particle moves in a uniform magnetic field. The path of the particle is circular when the velocity is",
        "options": ["1) Parallel to the field", "2) Anti-parallel to the field", "3) Perpendicular to the field", "4) At 45° to the field"],
        "correct_answer": 3,
        "subject": "Physics",
        "topic": "Moving Charges and Magnetism: Lorentz Force",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_069",
        "actual_question": "A proton moving with velocity 10⁶ m/s enters a magnetic field of 0.1 T perpendicular to its velocity. The radius of the circular path is (mass of proton = 1.67 × 10⁻²⁷ kg)",
        "options": ["1) 0.104 m", "2) 1.04 m", "3) 0.0104 m", "4) 10.4 m"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Moving Charges and Magnetism: Circular Motion in B",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_070",
        "actual_question": "The magnetic field at the center of a circular coil of radius R carrying current I with N turns is",
        "options": ["1) μ₀NI/(2R)", "2) μ₀NI/R", "3) μ₀I/(2NR)", "4) μ₀NI/(4R)"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Moving Charges and Magnetism: Biot-Savart Law",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_071",
        "actual_question": "Two parallel wires carrying currents in the same direction experience",
        "options": ["1) Repulsive force", "2) Attractive force", "3) No force", "4) Torque only"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Moving Charges and Magnetism: Force Between Parallel Wires",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_072",
        "actual_question": "A current loop of magnetic moment M is placed in a uniform magnetic field B. The torque on the loop when the angle between M and B is 30° is",
        "options": ["1) MB", "2) MB/2", "3) MB√3/2", "4) Zero"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Moving Charges and Magnetism: Torque on Current Loop",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_073",
        "actual_question": "A bar magnet of magnetic moment M is cut into two equal halves along its length. The magnetic moment of each piece is",
        "options": ["1) M", "2) M/2", "3) 2M", "4) M/4"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Magnetism and Matter: Bar Magnet",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_074",
        "actual_question": "The magnetic flux through a coil of 100 turns changes from 0.1 Wb to 0.3 Wb in 0.02 s. The induced EMF is",
        "options": ["1) 100 V", "2) 500 V", "3) 1000 V", "4) 200 V"],
        "correct_answer": 3,
        "subject": "Physics",
        "topic": "Electromagnetic Induction: Faraday's Law",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_075",
        "actual_question": "A coil of self-inductance 5 H carries a current of 2 A. The energy stored in the magnetic field is",
        "options": ["1) 5 J", "2) 10 J", "3) 20 J", "4) 2.5 J"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Electromagnetic Induction: Self Inductance",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_076",
        "actual_question": "In an LCR series circuit, the resonant frequency is 1000 Hz. If the inductance is doubled and capacitance is halved, the new resonant frequency is",
        "options": ["1) 500 Hz", "2) 1000 Hz", "3) 2000 Hz", "4) 250 Hz"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Alternating Current: LCR Circuit Resonance",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_077",
        "actual_question": "In an AC circuit, the voltage and current are given by V = 200sin(100πt) and I = 5sin(100πt + π/3). The power factor is",
        "options": ["1) 1", "2) 0.5", "3) √3/2", "4) 1/√2"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Alternating Current: Power Factor",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_078",
        "actual_question": "A transformer has 500 primary turns and 5000 secondary turns. If the primary voltage is 220 V, the secondary voltage is",
        "options": ["1) 22 V", "2) 220 V", "3) 2200 V", "4) 22000 V"],
        "correct_answer": 3,
        "subject": "Physics",
        "topic": "Alternating Current: Transformer",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_079",
        "actual_question": "The impedance of a series LCR circuit at resonance is",
        "options": ["1) √(R² + (XL - XC)²)", "2) R", "3) XL + XC", "4) Zero"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Alternating Current: Impedance",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_080",
        "actual_question": "According to Maxwell's equations, an oscillating electric field produces",
        "options": ["1) Static magnetic field", "2) Oscillating magnetic field", "3) Gravitational field", "4) No field"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Electromagnetic Waves: Maxwell's Equations",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_081",
        "actual_question": "The electromagnetic waves that are used in RADAR are",
        "options": ["1) X-rays", "2) Infrared", "3) Microwaves", "4) Ultraviolet"],
        "correct_answer": 3,
        "subject": "Physics",
        "topic": "Electromagnetic Waves: EM Spectrum",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_082",
        "actual_question": "The speed of electromagnetic waves in vacuum is given by",
        "options": ["1) √(μ₀ε₀)", "2) 1/√(μ₀ε₀)", "3) μ₀ε₀", "4) 1/(μ₀ε₀)"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Electromagnetic Waves: Speed of EM Waves",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_083",
        "actual_question": "In the photoelectric effect, the stopping potential for a certain metal surface is 2V when light of wavelength 300 nm is used. The work function of the metal is approximately (h = 6.63 × 10⁻³⁴ J⋅s, c = 3 × 10⁸ m/s)",
        "options": ["1) 2.14 eV", "2) 4.14 eV", "3) 6.14 eV", "4) 1.14 eV"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Dual Nature of Matter: Photoelectric Effect",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_084",
        "actual_question": "The de Broglie wavelength of an electron accelerated through a potential difference of 100 V is approximately",
        "options": ["1) 1.227 Å", "2) 0.1227 Å", "3) 12.27 Å", "4) 122.7 Å"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Dual Nature of Matter: de Broglie Wavelength",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_085",
        "actual_question": "In the Bohr model of hydrogen atom, the ratio of the radii of the first and second orbits is",
        "options": ["1) 1:2", "2) 1:4", "3) 2:1", "4) 4:1"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Atoms: Bohr Model",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_086",
        "actual_question": "The energy of an electron in the nth orbit of hydrogen atom is -13.6/n² eV. The energy required to remove an electron from the second orbit to infinity is",
        "options": ["1) 13.6 eV", "2) 3.4 eV", "3) 1.51 eV", "4) 0.85 eV"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Atoms: Hydrogen Spectrum",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_087",
        "actual_question": "The number of spectral lines obtained when an electron jumps from the 5th orbit to lower orbits is",
        "options": ["1) 4", "2) 6", "3) 10", "4) 20"],
        "correct_answer": 3,
        "subject": "Physics",
        "topic": "Atoms: Spectral Lines",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_088",
        "actual_question": "The binding energy per nucleon is maximum for",
        "options": ["1) Hydrogen", "2) Uranium", "3) Iron", "4) Helium"],
        "correct_answer": 3,
        "subject": "Physics",
        "topic": "Nuclear Physics: Binding Energy",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_089",
        "actual_question": "The half-life of a radioactive substance is 20 days. The time taken for 7/8 of the substance to disintegrate is",
        "options": ["1) 40 days", "2) 60 days", "3) 80 days", "4) 100 days"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Nuclear Physics: Radioactive Decay",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_090",
        "actual_question": "In nuclear fission, the mass defect is converted into energy according to",
        "options": ["1) E = mc", "2) E = mc²", "3) E = m²c", "4) E = m/c²"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Nuclear Physics: Mass-Energy Equivalence",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_091",
        "actual_question": "In a p-n junction diode, the width of the depletion region increases when",
        "options": ["1) Forward bias increases", "2) Reverse bias increases", "3) Temperature increases", "4) Doping increases"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Semiconductor Devices: p-n Junction",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_092",
        "actual_question": "A Zener diode is used as a",
        "options": ["1) Rectifier", "2) Amplifier", "3) Voltage regulator", "4) Oscillator"],
        "correct_answer": 3,
        "subject": "Physics",
        "topic": "Semiconductor Devices: Zener Diode",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_093",
        "actual_question": "The current gain β of a transistor in common emitter configuration is 50. If the base current is 20 μA, the collector current is",
        "options": ["1) 0.5 mA", "2) 1 mA", "3) 2 mA", "4) 10 mA"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Semiconductor Devices: Transistor",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_094",
        "actual_question": "The truth table with output 1 only when both inputs are 1 corresponds to",
        "options": ["1) OR gate", "2) AND gate", "3) NOT gate", "4) NOR gate"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Semiconductor Devices: Logic Gates",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_095",
        "actual_question": "A projectile has the same range for two angles of projection. If one angle is 30°, the other angle is",
        "options": ["1) 45°", "2) 60°", "3) 90°", "4) 120°"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Kinematics: Projectile Motion",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_096",
        "actual_question": "A car starts from rest and attains a speed of 72 km/h in 10 seconds. The distance covered by the car in this time is",
        "options": ["1) 50 m", "2) 100 m", "3) 200 m", "4) 360 m"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Kinematics: Equations of Motion",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_097",
        "actual_question": "A ball is thrown horizontally from a height of 80 m with a velocity of 20 m/s. The time taken to reach the ground is (g = 10 m/s²)",
        "options": ["1) 2 s", "2) 4 s", "3) 8 s", "4) 16 s"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Kinematics: Projectile Motion",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_098",
        "actual_question": "The velocity-time graph of a body is a straight line with negative slope. The body is undergoing",
        "options": ["1) Uniform acceleration", "2) Uniform retardation", "3) Non-uniform acceleration", "4) Zero acceleration"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Kinematics: Motion Graphs",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_099",
        "actual_question": "Two bodies are projected vertically upwards from the same point with velocities u₁ and u₂ (u₁ > u₂). The ratio of maximum heights reached is",
        "options": ["1) u₁/u₂", "2) u₁²/u₂²", "3) u₂/u₁", "4) √(u₁/u₂)"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Kinematics: Vertical Motion",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_100",
        "actual_question": "A body moving with initial velocity u decelerates uniformly and comes to rest after covering a distance s. The initial velocity u is",
        "options": ["1) √(2as)", "2) √(as)", "3) 2as", "4) as"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Kinematics: Equations of Motion",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_101",
        "actual_question": "A block of mass m is pulled on a rough horizontal surface with a force F at angle θ with the horizontal. The coefficient of friction is μ. The acceleration of the block is",
        "options": ["1) (Fcosθ - μ(mg - Fsinθ))/m", "2) (Fcosθ - μmg)/m", "3) F/m - μg", "4) (F - μmg)/m"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Laws of Motion: Friction",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_102",
        "actual_question": "A lift is accelerating upwards with acceleration a. The apparent weight of a person of mass m in the lift is",
        "options": ["1) mg", "2) m(g + a)", "3) m(g - a)", "4) ma"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Laws of Motion: Apparent Weight",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_103",
        "actual_question": "A 0.5 kg ball moving at 4 m/s collides head-on with a 1 kg ball at rest. If the collision is perfectly elastic, the velocity of the 0.5 kg ball after collision is",
        "options": ["1) -4/3 m/s", "2) 4/3 m/s", "3) -8/3 m/s", "4) 8/3 m/s"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Work, Energy and Power: Elastic Collision",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_104",
        "actual_question": "A disc of radius R is rotating with angular velocity ω. The linear velocity at a point on its rim is v. The angular velocity at a point R/2 from the center is",
        "options": ["1) ω/2", "2) ω", "3) 2ω", "4) v/R"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Rotational Motion: Angular Velocity",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_105",
        "actual_question": "A uniform rod of mass M and length L is pivoted at one end. The moment of inertia about the pivot is",
        "options": ["1) ML²/12", "2) ML²/3", "3) ML²/2", "4) ML²"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Rotational Motion: Moment of Inertia",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_106",
        "actual_question": "The gravitational potential energy of a body of mass m at height h from the Earth's surface is (R = radius of Earth, M = mass of Earth)",
        "options": ["1) -GMm/(R+h)", "2) GMm/(R+h)", "3) -GMm/R", "4) mgh"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Gravitation: Gravitational Potential Energy",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_107",
        "actual_question": "If the distance between two masses is tripled, the gravitational force between them becomes",
        "options": ["1) 1/3 of original", "2) 1/9 of original", "3) 3 times original", "4) 9 times original"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Gravitation: Newton's Law of Gravitation",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_108",
        "actual_question": "The stress required to double the length of a wire of Young's modulus Y is",
        "options": ["1) Y/2", "2) Y", "3) 2Y", "4) Y/4"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Mechanical Properties of Solids: Stress and Strain",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_109",
        "actual_question": "A liquid drop of radius R breaks into 8 smaller drops of equal size. The ratio of surface energy of smaller drops to the original drop is",
        "options": ["1) 1:1", "2) 2:1", "3) 4:1", "4) 8:1"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Mechanical Properties of Fluids: Surface Tension",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_110",
        "actual_question": "A metal sphere of radius r at temperature T₁ is placed in surroundings of temperature T₂ (T₁ > T₂). The rate of cooling is proportional to",
        "options": ["1) (T₁ - T₂)", "2) (T₁⁴ - T₂⁴)", "3) (T₁² - T₂²)", "4) (T₁ - T₂)²"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Thermal Properties: Stefan's Law",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_111",
        "actual_question": "Two rods of lengths L₁ and L₂ and coefficients of linear expansion α₁ and α₂ are joined end to end. For zero net expansion, the ratio L₁/L₂ is",
        "options": ["1) α₂/α₁", "2) α₁/α₂", "3) α₁α₂", "4) 1/(α₁α₂)"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Thermal Properties: Linear Expansion",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_112",
        "actual_question": "The ratio Cp/Cv for a monoatomic ideal gas is",
        "options": ["1) 7/5", "2) 5/3", "3) 4/3", "4) 3/2"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Kinetic Theory of Gases: Specific Heat Ratio",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_113",
        "actual_question": "A damped simple harmonic oscillator has a time period of 2 s. The amplitude reduces to half after 10 oscillations. The damping coefficient is related to",
        "options": ["1) Exponential decay", "2) Linear decay", "3) No decay", "4) Quadratic decay"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Oscillations: Damped SHM",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_114",
        "actual_question": "A stretched string of length 1 m vibrates in its third harmonic. The distance between consecutive nodes is",
        "options": ["1) 1 m", "2) 1/3 m", "3) 2/3 m", "4) 1/6 m"],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Waves: Harmonics of String",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_115",
        "actual_question": "The intensity of electromagnetic radiation is proportional to the square of the",
        "options": ["1) Frequency", "2) Wavelength", "3) Electric field amplitude", "4) Speed"],
        "correct_answer": 3,
        "subject": "Physics",
        "topic": "Electromagnetic Waves: Intensity",
        "difficulty_tag": "Medium"
    },
]

def upload():
    print(f"Uploading {len(questions)} Physics questions...")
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
