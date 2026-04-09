from supabase import create_client, Client

SUPABASE_URL = "https://ucipqjzpoaovpjjnopfb.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InVjaXBxanpwb2FvdnBqam5vcGZiIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NzU1MjA5NzAsImV4cCI6MjA5MTA5Njk3MH0.TNCNd2fcCFxCCzvu2rPVtsEXmZIeZvHDH3z9L_7lz1I"

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

questions = [
    # ============================================================
    # MATHEMATICS — 61 Questions (MATHS_277 to MATHS_337)
    # Focus: Underrepresented EAMCET-important topics
    # ============================================================

    # --- Integration (huge EAMCET weightage, currently ~2 questions) ---
    {
        "question_id": "EAMCET_MATHS_277",
        "actual_question": "∫ sin²x cos²x dx equals",
        "options": ["1) x/8 − sin4x/32 + C", "2) sin⁴x/4 + C", "3) x/4 + C", "4) cos⁴x/4 + C"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Calculus: Integration of Trigonometric Functions",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_278",
        "actual_question": "∫ e^x(sin x + cos x) dx equals",
        "options": ["1) e^x sin x + C", "2) e^x cos x + C", "3) e^x(sin x − cos x) + C", "4) e^x tan x + C"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Calculus: Integration by Parts (e^x type)",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_279",
        "actual_question": "∫₀^(π/2) log(tan x) dx equals",
        "options": ["1) 0", "2) π/2", "3) 1", "4) π/4"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Calculus: Definite Integral Property",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_MATHS_280",
        "actual_question": "∫ dx/√(9 − x²) equals",
        "options": ["1) sin⁻¹(x/3) + C", "2) cos⁻¹(x/3) + C", "3) tan⁻¹(x/3) + C", "4) log|x + √(9−x²)| + C"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Calculus: Standard Integral (Inverse Trig)",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_281",
        "actual_question": "∫₀^1 x⁴(1−x)⁴ dx / ∫₀^1 x²(1−x)² dx equals",
        "options": ["1) 1/30", "2) 1/3", "3) 1/10", "4) 1/6"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Calculus: Beta Function Ratio",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_MATHS_282",
        "actual_question": "∫ x/(x² + 1) dx equals",
        "options": ["1) (1/2)log|x² + 1| + C", "2) log|x² + 1| + C", "3) tan⁻¹x + C", "4) x²/2 + C"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Calculus: Integration by Substitution (f'/f type)",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_283",
        "actual_question": "∫ sec³x dx using reduction formula gives",
        "options": ["1) (1/2)[sec x tan x + log|sec x + tan x|] + C", "2) sec x tan x + C", "3) (1/2)sec²x + C", "4) tan²x/2 + C"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Calculus: Integration Reduction Formula",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_MATHS_284",
        "actual_question": "∫₋₁^1 |x| dx equals",
        "options": ["1) 0", "2) 1", "3) 2", "4) 1/2"],
        "correct_answer": 2,
        "subject": "Mathematics",
        "topic": "Calculus: Definite Integral of Modulus",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_285",
        "actual_question": "The area enclosed between y = x² and y = x is",
        "options": ["1) 1/6", "2) 1/3", "3) 1/2", "4) 1/4"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Calculus: Area Between Curves",
        "difficulty_tag": "Medium"
    },

    # --- Differentiation (high weightage) ---
    {
        "question_id": "EAMCET_MATHS_286",
        "actual_question": "If y = sin⁻¹(2x/(1+x²)), then dy/dx equals",
        "options": ["1) 2/(1+x²)", "2) 1/(1+x²)", "3) 2x/(1+x²)", "4) −2/(1+x²)"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Calculus: Differentiation of Inverse Trig",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_287",
        "actual_question": "If y = (sin x)^(cos x), then dy/dx at x = π/2 is",
        "options": ["1) 0", "2) 1", "3) −1", "4) π/2"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Calculus: Logarithmic Differentiation (Trig)",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_MATHS_288",
        "actual_question": "If f(x) = x³ − 6x² + 9x + 15, then f(x) has a local maximum at",
        "options": ["1) x = 1", "2) x = 3", "3) x = 5", "4) x = 0"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Calculus: Maxima and Minima",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_289",
        "actual_question": "The derivative of tan⁻¹(cos x/(1 + sin x)) is",
        "options": ["1) −1/2", "2) 1/2", "3) −1", "4) 1"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Calculus: Differentiation Simplification",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_MATHS_290",
        "actual_question": "The rate of change of area of a circle with respect to its radius r when r = 5 cm is",
        "options": ["1) 10π cm²/cm", "2) 5π cm²/cm", "3) 25π cm²/cm", "4) 20π cm²/cm"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Calculus: Application of Derivatives (Rate of Change)",
        "difficulty_tag": "Medium"
    },

    # --- Differential Equations ---
    {
        "question_id": "EAMCET_MATHS_291",
        "actual_question": "The integrating factor of the differential equation dy/dx + y/x = x² is",
        "options": ["1) x", "2) 1/x", "3) e^x", "4) log x"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Calculus: Linear DE Integrating Factor",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_292",
        "actual_question": "The solution of dy/dx = (x + y)/(x − y) is a",
        "options": ["1) Homogeneous equation", "2) Linear equation", "3) Bernoulli equation", "4) Exact equation"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Calculus: Homogeneous Differential Equation",
        "difficulty_tag": "Medium"
    },

    # --- Coordinate Geometry (high weightage ~15%) ---
    {
        "question_id": "EAMCET_MATHS_293",
        "actual_question": "The equation of the circle passing through (0, 0), (a, 0), and (0, b) is",
        "options": ["1) x² + y² − ax − by = 0", "2) x² + y² + ax + by = 0", "3) x² + y² = a² + b²", "4) x² + y² − 2ax − 2by = 0"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Circles: Circle Through Three Points",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_294",
        "actual_question": "The length of the tangent from (5, 4) to the circle x² + y² − 6x − 4y + 3 = 0 is",
        "options": ["1) √10", "2) √15", "3) √20", "4) √5"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Circles: Length of Tangent",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_295",
        "actual_question": "The focus of the parabola x² = −16y is",
        "options": ["1) (0, −4)", "2) (0, 4)", "3) (−4, 0)", "4) (4, 0)"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Coordinate Geometry: Parabola Focus",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_296",
        "actual_question": "The equation of the tangent to the ellipse x²/16 + y²/9 = 1 at the point (4cosθ, 3sinθ) is",
        "options": ["1) (x cosθ)/4 + (y sinθ)/3 = 1", "2) (x sinθ)/4 + (y cosθ)/3 = 1", "3) x/4 + y/3 = 1", "4) 4x cosθ + 3y sinθ = 1"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Coordinate Geometry: Tangent to Ellipse",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_297",
        "actual_question": "The asymptotes of the hyperbola x²/9 − y²/16 = 1 are",
        "options": ["1) y = ±(4/3)x", "2) y = ±(3/4)x", "3) y = ±x", "4) y = ±(16/9)x"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Coordinate Geometry: Hyperbola Asymptotes",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_298",
        "actual_question": "The image of the point (3, 8) with respect to the line x + 3y = 7 is",
        "options": ["1) (−1, −4)", "2) (1, 4)", "3) (−3, −8)", "4) (5, 2)"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Straight Lines: Image of a Point",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_MATHS_299",
        "actual_question": "The angle between the tangents drawn from (1, 4) to the parabola y² = 4x is",
        "options": ["1) π/3", "2) π/4", "3) π/6", "4) π/2"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Coordinate Geometry: Angle Between Tangents",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_MATHS_300",
        "actual_question": "The radical axis of the circles x² + y² − 2x − 4y + 1 = 0 and x² + y² − 4x − 6y + 4 = 0 is",
        "options": ["1) 2x + 2y − 3 = 0", "2) x + y = 3", "3) 2x + 2y = 3", "4) x − y = 1"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Circles: Radical Axis",
        "difficulty_tag": "Medium"
    },

    # --- Probability & Statistics ---
    {
        "question_id": "EAMCET_MATHS_301",
        "actual_question": "If P(A) = 0.4, P(B) = 0.5 and P(A ∪ B) = 0.7, then P(A ∩ B) is",
        "options": ["1) 0.2", "2) 0.3", "3) 0.1", "4) 0.5"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Probability: Addition Theorem",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_302",
        "actual_question": "A bag contains 5 red and 3 blue balls. Two balls are drawn at random. The probability that both are red is",
        "options": ["1) 5/14", "2) 10/28", "3) 5/8", "4) 3/8"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Probability: Drawing Without Replacement",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_303",
        "actual_question": "If X follows binomial distribution with n = 6 and p = 1/3, then P(X = 2) is",
        "options": ["1) 80/243", "2) 160/729", "3) 240/729", "4) 20/243"],
        "correct_answer": 3,
        "subject": "Mathematics",
        "topic": "Probability: Binomial Distribution P(X=k)",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_MATHS_304",
        "actual_question": "The variance of the first n natural numbers is",
        "options": ["1) (n² − 1)/12", "2) (n + 1)/12", "3) n(n+1)/12", "4) (n² − 1)/6"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Statistics: Variance of Natural Numbers",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_305",
        "actual_question": "Bayes' theorem is used to find",
        "options": ["1) Prior probability", "2) Posterior probability", "3) Marginal probability", "4) Conditional independence"],
        "correct_answer": 2,
        "subject": "Mathematics",
        "topic": "Probability: Bayes' Theorem",
        "difficulty_tag": "Medium"
    },

    # --- Permutations & Combinations ---
    {
        "question_id": "EAMCET_MATHS_306",
        "actual_question": "The number of ways to arrange the letters of the word 'MISSISSIPPI' is",
        "options": ["1) 34650", "2) 11!", "3) 11!/(4!4!2!)", "4) 11!/(4!2!)"],
        "correct_answer": 3,
        "subject": "Mathematics",
        "topic": "Permutations: Arrangements with Repetition",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_307",
        "actual_question": "The number of diagonals of a polygon with n sides is",
        "options": ["1) n(n−3)/2", "2) n(n−1)/2", "3) n(n−2)/2", "4) n(n+1)/2"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Combinations: Diagonals of Polygon",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_308",
        "actual_question": "The number of ways to distribute 10 identical balls into 3 distinct boxes is",
        "options": ["1) ¹²C₂", "2) ¹⁰C₃", "3) 3¹⁰", "4) 10³"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Combinations: Stars and Bars",
        "difficulty_tag": "Difficult"
    },

    # --- Sequences & Series ---
    {
        "question_id": "EAMCET_MATHS_309",
        "actual_question": "The sum of the infinite GP 1 + 1/2 + 1/4 + 1/8 + ... is",
        "options": ["1) 2", "2) 3", "3) 4", "4) ∞"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Sequences: Infinite GP Sum",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_310",
        "actual_question": "If the AM and GM of two positive numbers are 5 and 4 respectively, then the HM is",
        "options": ["1) 16/5", "2) 20/4", "3) 10/3", "4) 8/5"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Sequences: AM-GM-HM Relation",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_311",
        "actual_question": "The nth term of the series 1, 4, 9, 16, 25, ... is",
        "options": ["1) n²", "2) 2n", "3) n(n+1)", "4) n(n−1)"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Sequences: General Term of Series",
        "difficulty_tag": "Medium"
    },

    # --- Binomial Theorem ---
    {
        "question_id": "EAMCET_MATHS_312",
        "actual_question": "The middle term in the expansion of (x + 1/x)¹⁰ is",
        "options": ["1) ¹⁰C₅", "2) ¹⁰C₅ x⁵", "3) ¹⁰C₅ / x⁵", "4) ¹⁰C₄ x"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Binomial Theorem: Middle Term",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_313",
        "actual_question": "The sum of the binomial coefficients in (1 + x)ⁿ is",
        "options": ["1) 2ⁿ", "2) n!", "3) nⁿ", "4) 2n"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Binomial Theorem: Sum of Coefficients",
        "difficulty_tag": "Medium"
    },

    # --- Complex Numbers ---
    {
        "question_id": "EAMCET_MATHS_314",
        "actual_question": "The modulus of the complex number (3 + 4i)/(1 − 2i) is",
        "options": ["1) √5", "2) 5", "3) 5/√5", "4) √(5/5)"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Complex Numbers: Modulus of Quotient",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_315",
        "actual_question": "The argument of the complex number −1 + i is",
        "options": ["1) 3π/4", "2) π/4", "3) −π/4", "4) −3π/4"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Complex Numbers: Argument",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_316",
        "actual_question": "If z = cosθ + i sinθ, then zⁿ + 1/zⁿ equals",
        "options": ["1) 2cos nθ", "2) 2sin nθ", "3) 2i sin nθ", "4) cos nθ + i sin nθ"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Complex Numbers: De Moivre's Theorem",
        "difficulty_tag": "Medium"
    },

    # --- Quadratic Equations ---
    {
        "question_id": "EAMCET_MATHS_317",
        "actual_question": "If the roots of ax² + bx + c = 0 are in the ratio m:n, then",
        "options": ["1) mnb² = (m+n)²ac", "2) mb² = nac", "3) b² = 4mnac", "4) (m+n)b = mnac"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Quadratic Equations: Ratio of Roots",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_MATHS_318",
        "actual_question": "The nature of roots of 2x² − 3x + 5 = 0 is",
        "options": ["1) Complex conjugate", "2) Real and equal", "3) Real and distinct", "4) Rational"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Quadratic Equations: Nature of Roots",
        "difficulty_tag": "Medium"
    },

    # --- Partial Fractions ---
    {
        "question_id": "EAMCET_MATHS_319",
        "actual_question": "The partial fraction decomposition of 1/((x−1)(x−2)) is",
        "options": ["1) 1/(x−2) − 1/(x−1)", "2) 1/(x−1) − 1/(x−2)", "3) 1/(x−1) + 1/(x−2)", "4) 2/(x−1) − 1/(x−2)"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Algebra: Partial Fractions",
        "difficulty_tag": "Medium"
    },

    # --- 3D Geometry ---
    {
        "question_id": "EAMCET_MATHS_320",
        "actual_question": "The direction cosines of the line joining (1, 2, 3) and (4, 6, 3) are proportional to",
        "options": ["1) 3, 4, 0", "2) 1, 2, 3", "3) 3, 4, 6", "4) 5, 4, 0"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "3D Geometry: Direction Cosines",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_321",
        "actual_question": "The equation of the plane passing through (1, 1, 1) and perpendicular to the line x/2 = y/3 = z/4 is",
        "options": ["1) 2x + 3y + 4z = 9", "2) x + y + z = 3", "3) 2x + 3y + 4z = 3", "4) x − y + z = 1"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "3D Geometry: Plane Perpendicular to Line",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_322",
        "actual_question": "The distance of the point (2, 3, 4) from the plane 3x + 2y + z = 2 is",
        "options": ["1) 16/√14", "2) 14/√16", "3) 16/14", "4) √14"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "3D Geometry: Distance from Plane",
        "difficulty_tag": "Medium"
    },

    # --- Vectors ---
    {
        "question_id": "EAMCET_MATHS_323",
        "actual_question": "If a⃗ = î + 2ĵ + 3k̂ and b⃗ = 2î + 4ĵ + 6k̂, then the angle between a⃗ and b⃗ is",
        "options": ["1) 0°", "2) 90°", "3) 180°", "4) 45°"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Vectors: Angle Between Parallel Vectors",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_324",
        "actual_question": "The scalar triple product [a⃗ b⃗ c⃗] = 0 implies",
        "options": ["1) The vectors are coplanar", "2) The vectors are collinear", "3) The vectors are perpendicular", "4) The vectors are unit vectors"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Vectors: Scalar Triple Product",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_325",
        "actual_question": "The area of a triangle with vertices A(1,1,1), B(1,2,3), C(2,3,1) is",
        "options": ["1) √(21)/2", "2) √21", "3) √(42)/2", "4) 3"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Vectors: Area of Triangle Using Cross Product",
        "difficulty_tag": "Difficult"
    },

    # --- Limits & Continuity ---
    {
        "question_id": "EAMCET_MATHS_326",
        "actual_question": "lim(x→0) (e^x − 1)/x equals",
        "options": ["1) 1", "2) 0", "3) e", "4) ∞"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Calculus: Standard Limit (e^x)",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_327",
        "actual_question": "lim(x→∞) (1 + 1/x)^x equals",
        "options": ["1) e", "2) 1", "3) ∞", "4) 0"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Calculus: Limit Definition of e",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_328",
        "actual_question": "lim(x→0) (tan x − sin x)/x³ equals",
        "options": ["1) 1/2", "2) 1", "3) 0", "4) ∞"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Calculus: Limit Using Expansions",
        "difficulty_tag": "Difficult"
    },

    # --- Mean Value Theorems ---
    {
        "question_id": "EAMCET_MATHS_329",
        "actual_question": "Lagrange's Mean Value Theorem states that there exists c ∈ (a,b) such that f'(c) equals",
        "options": ["1) (f(b) − f(a))/(b − a)", "2) f(a) + f(b)", "3) (b − a)/(f(b) − f(a))", "4) f(b)/f(a)"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Calculus: LMVT",
        "difficulty_tag": "Medium"
    },

    # --- Linear Programming ---
    {
        "question_id": "EAMCET_MATHS_330",
        "actual_question": "In linear programming, the optimal solution always lies at",
        "options": ["1) A corner point of the feasible region", "2) The centre of the feasible region", "3) Any point in the region", "4) The origin"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Linear Programming: Optimal Solution",
        "difficulty_tag": "Medium"
    },

    # --- More Trigonometry ---
    {
        "question_id": "EAMCET_MATHS_331",
        "actual_question": "In triangle ABC, a/sin A = b/sin B = c/sin C is known as",
        "options": ["1) Sine rule", "2) Cosine rule", "3) Tangent rule", "4) Projection rule"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Trigonometry: Sine Rule",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_332",
        "actual_question": "cos²A − sin²A equals",
        "options": ["1) cos 2A", "2) sin 2A", "3) 2cos A", "4) 2sin A"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Trigonometry: Double Angle Identity",
        "difficulty_tag": "Medium"
    },

    # --- Sets & Relations ---
    {
        "question_id": "EAMCET_MATHS_333",
        "actual_question": "A relation R on set A is an equivalence relation if it is",
        "options": ["1) Reflexive, symmetric and transitive", "2) Reflexive and symmetric only", "3) Symmetric and transitive only", "4) Reflexive and transitive only"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Sets & Relations: Equivalence Relation",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_334",
        "actual_question": "If A = {1, 2, 3} and B = {a, b}, then the number of functions from A to B is",
        "options": ["1) 8", "2) 6", "3) 9", "4) 4"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Sets & Relations: Number of Functions",
        "difficulty_tag": "Medium"
    },

    # --- Mathematical Reasoning & Boolean Algebra ---
    {
        "question_id": "EAMCET_MATHS_335",
        "actual_question": "The negation of 'All students are intelligent' is",
        "options": ["1) Some students are not intelligent", "2) No student is intelligent", "3) All students are not intelligent", "4) Some students are intelligent"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Mathematical Reasoning: Negation of Quantified Statement",
        "difficulty_tag": "Medium"
    },

    # --- Determinants ---
    {
        "question_id": "EAMCET_MATHS_336",
        "actual_question": "If A is a 3×3 matrix with |A| = 5, then |3A| equals",
        "options": ["1) 135", "2) 15", "3) 45", "4) 5"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Matrices: Scalar Multiplication of Determinant",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATHS_337",
        "actual_question": "The system of equations x + y + z = 6, x − y + z = 2, 2x + y − z = 1 has",
        "options": ["1) Unique solution", "2) No solution", "3) Infinitely many solutions", "4) Two solutions"],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Matrices: System Consistency Check",
        "difficulty_tag": "Medium"
    },

    # ============================================================
    # PHYSICS — 25 Questions (PHY_276 to PHY_300)
    # Fill remaining gaps
    # ============================================================

    {
        "question_id": "EAMCET_PHY_276",
        "actual_question": "The SI unit of magnetic flux is",
        "options": ["1) Weber", "2) Tesla", "3) Henry", "4) Gauss"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Electromagnetic Induction: SI Unit of Flux",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_277",
        "actual_question": "The work done in moving a charge of 5 C through a potential difference of 12 V is",
        "options": ["1) 60 J", "2) 2.4 J", "3) 17 J", "4) 0.42 J"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Electrostatics: Work Done on Charge",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_278",
        "actual_question": "A satellite is revolving around the earth with orbital velocity v. If its orbit radius is doubled, the new orbital velocity is",
        "options": ["1) v/√2", "2) v√2", "3) v/2", "4) 2v"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Gravitation: Orbital Velocity Change",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_279",
        "actual_question": "In a compound microscope, the magnifying power is given by",
        "options": ["1) (−L/f₀)(D/f_e)", "2) f₀/f_e", "3) f_e/f₀", "4) f₀ + f_e"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Ray Optics: Compound Microscope",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_280",
        "actual_question": "The dimension of impulse is the same as that of",
        "options": ["1) Momentum", "2) Force", "3) Energy", "4) Power"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Units & Dimensions: Impulse Dimension",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_281",
        "actual_question": "If the length of a simple pendulum is increased by 44%, then its time period increases by approximately",
        "options": ["1) 20%", "2) 22%", "3) 44%", "4) 10%"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Oscillations: Pendulum Length Change",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_282",
        "actual_question": "The ratio of intensities of two waves is 9:1. The ratio of their amplitudes is",
        "options": ["1) 3:1", "2) 9:1", "3) 81:1", "4) √3:1"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Waves: Intensity-Amplitude Relation",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_283",
        "actual_question": "When a convex lens is placed in water (μ_water = 4/3), its focal length",
        "options": ["1) Increases", "2) Decreases", "3) Remains same", "4) Becomes infinite"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Ray Optics: Lens in Medium",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_284",
        "actual_question": "The quality factor Q of an LCR circuit at resonance is",
        "options": ["1) ωL/R", "2) R/ωL", "3) ωR/L", "4) L/(ωR)"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Alternating Current: Quality Factor",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_285",
        "actual_question": "For a gas undergoing reversible adiabatic change, TVᵞ⁻¹ = constant. For a monoatomic gas (γ = 5/3), if volume is doubled, the temperature",
        "options": ["1) Decreases by factor 2^(2/3)", "2) Increases by factor 2", "3) Remains same", "4) Halves"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Thermodynamics: Adiabatic TV Relation",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_286",
        "actual_question": "The apparent frequency of a siren when it moves towards a stationary observer increases. This is an example of",
        "options": ["1) Doppler effect", "2) Interference", "3) Diffraction", "4) Resonance"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Waves: Doppler Effect Concept",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_287",
        "actual_question": "Two identical springs of spring constant k connected in parallel have an effective spring constant of",
        "options": ["1) 2k", "2) k/2", "3) k", "4) 4k"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Oscillations: Springs in Parallel",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_288",
        "actual_question": "The electric flux through a closed surface enclosing a charge q is",
        "options": ["1) q/ε₀", "2) q×ε₀", "3) q/(4πε₀)", "4) 4πq/ε₀"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Electrostatics: Gauss's Law Statement",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_289",
        "actual_question": "Eddy currents are reduced by using",
        "options": ["1) Laminated cores", "2) Thick solid cores", "3) Copper cores", "4) Wooden cores"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Electromagnetic Induction: Eddy Currents",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_290",
        "actual_question": "The velocity of light in vacuum is approximately",
        "options": ["1) 3 × 10⁸ m/s", "2) 3 × 10⁶ m/s", "3) 3 × 10¹⁰ m/s", "4) 3 × 10⁵ m/s"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Electromagnetic Waves: Speed of Light",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_291",
        "actual_question": "If a body moves in a circle of radius r with constant speed v, the magnitude of change in velocity when it traverses a quarter circle is",
        "options": ["1) v√2", "2) v", "3) 2v", "4) v/√2"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Kinematics: Change in Velocity in Circular Motion",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_292",
        "actual_question": "The moment of inertia of a hollow sphere of mass M and radius R about a diameter is",
        "options": ["1) 2MR²/3", "2) MR²/2", "3) 2MR²/5", "4) MR²"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Rotational Motion: Hollow Sphere MOI",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_293",
        "actual_question": "The relationship between electric field E and potential V is",
        "options": ["1) E = −dV/dr", "2) E = dV/dr", "3) E = V/r", "4) E = V × r"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Electrostatics: E-V Relation",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_294",
        "actual_question": "In Young's double slit experiment, if one slit is covered, then",
        "options": ["1) Fringes disappear, uniform illumination", "2) Fringes become brighter", "3) Fringe width doubles", "4) No change"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Wave Optics: YDSE Single Slit Effect",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_295",
        "actual_question": "A convex lens of focal length f produces a real image of magnification 2. The object distance is",
        "options": ["1) 3f/2", "2) 2f", "3) f", "4) 3f"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Ray Optics: Magnification and Object Distance",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_296",
        "actual_question": "In a series RLC circuit, the condition for maximum current is",
        "options": ["1) XL = XC (resonance)", "2) XL > XC", "3) R = 0", "4) XC > XL"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Alternating Current: Resonance Condition",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_297",
        "actual_question": "An electron and a proton have the same kinetic energy. Which has the larger de Broglie wavelength?",
        "options": ["1) Electron", "2) Proton", "3) Both same", "4) Cannot determine"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Dual Nature of Matter: Wavelength Comparison",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_298",
        "actual_question": "The centre of mass of a uniform semicircular ring of radius R lies at a distance of ____ from the centre",
        "options": ["1) 2R/π", "2) R/2", "3) 4R/3π", "4) R/π"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Rotational Motion: Centre of Mass",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_PHY_299",
        "actual_question": "The temperature at which the resistance of a conductor becomes zero is called",
        "options": ["1) Transition temperature (superconducting)", "2) Absolute zero", "3) Debye temperature", "4) Curie temperature"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Current Electricity: Superconductivity",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_300",
        "actual_question": "The magnifying power of an astronomical telescope in normal adjustment is",
        "options": ["1) f₀/f_e", "2) f_e/f₀", "3) f₀ × f_e", "4) f₀ + f_e"],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Ray Optics: Astronomical Telescope",
        "difficulty_tag": "Medium"
    },

    # ============================================================
    # CHEMISTRY — 35 Questions (CHEM_266 to CHEM_300)
    # Fill remaining gaps
    # ============================================================

    {
        "question_id": "EAMCET_CHEM_266",
        "actual_question": "The reagent used to convert a primary alcohol to an aldehyde without further oxidation is",
        "options": ["1) PCC (Pyridinium chlorochromate)", "2) KMnO₄", "3) K₂Cr₂O₇", "4) HNO₃"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Alcohols: Selective Oxidation (PCC)",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_267",
        "actual_question": "The product of Friedel-Crafts alkylation of benzene with CH₃Cl in the presence of anhydrous AlCl₃ is",
        "options": ["1) Toluene", "2) Chlorobenzene", "3) Benzaldehyde", "4) Aniline"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Hydrocarbons: Friedel-Crafts Alkylation",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_268",
        "actual_question": "Frenkel defect is common in crystals where",
        "options": ["1) The cation is much smaller than the anion", "2) Both ions are of similar size", "3) The crystal is molecular", "4) It is amorphous"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Solid State: Frenkel Defect",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_269",
        "actual_question": "The hybridization of carbon in diamond is",
        "options": ["1) sp³", "2) sp²", "3) sp", "4) sp³d"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "p-Block Elements: Diamond Hybridization",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_270",
        "actual_question": "Among the following, the strongest Lewis acid is",
        "options": ["1) BF₃", "2) BCl₃", "3) BBr₃", "4) BI₃"],
        "correct_answer": 4,
        "subject": "Chemistry",
        "topic": "Chemical Bonding: Lewis Acid Strength of BX₃",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_CHEM_271",
        "actual_question": "The number of sigma and pi bonds in benzene (C₆H₆) are",
        "options": ["1) 12 sigma, 3 pi", "2) 6 sigma, 6 pi", "3) 12 sigma, 6 pi", "4) 9 sigma, 3 pi"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Chemical Bonding: Sigma-Pi Bonds in Benzene",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_272",
        "actual_question": "The correct electronic configuration of Cu (Z = 29) is",
        "options": ["1) [Ar] 3d¹⁰ 4s¹", "2) [Ar] 3d⁹ 4s²", "3) [Ar] 3d¹⁰ 4s²", "4) [Ar] 3d⁸ 4s²"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "d-Block Elements: Anomalous Configuration of Cu",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_273",
        "actual_question": "Ozone is a bent molecule with bond angle approximately",
        "options": ["1) 117°", "2) 180°", "3) 120°", "4) 109.5°"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "p-Block Elements: Ozone Structure",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_274",
        "actual_question": "Which of the following is the strongest acid?",
        "options": ["1) HClO₄", "2) HClO₃", "3) HClO₂", "4) HClO"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "p-Block Elements: Oxyacid Strength",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_275",
        "actual_question": "The law of mass action was proposed by",
        "options": ["1) Guldberg and Waage", "2) Le Chatelier", "3) Arrhenius", "4) Van't Hoff"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Chemical Equilibrium: Law of Mass Action",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_276",
        "actual_question": "The IUPAC name of the compound [Pt(NH₃)₂Cl₂] (cis form) is",
        "options": ["1) cis-Diamminedichloridoplatinum(II)", "2) Platinum diammine chloride", "3) Dichlorodiammineplatinum", "4) Platinous ammine chloride"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Coordination Compounds: Cisplatin Nomenclature",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_277",
        "actual_question": "Inert pair effect is shown by elements of",
        "options": ["1) Group 13, 14, 15", "2) Group 1, 2", "3) d-block elements", "4) f-block elements"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "p-Block Elements: Inert Pair Effect",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_278",
        "actual_question": "The type of isomerism exhibited by [Co(en)₃]³⁺ is",
        "options": ["1) Optical isomerism", "2) Geometrical isomerism", "3) Ionization isomerism", "4) Linkage isomerism"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Coordination Compounds: Optical Isomerism",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_279",
        "actual_question": "Benedict's solution is used to test for",
        "options": ["1) Reducing sugars", "2) Amino acids", "3) Fats", "4) Proteins"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Biomolecules: Benedict's Test",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_280",
        "actual_question": "Vulcanization of rubber involves heating natural rubber with",
        "options": ["1) Sulphur", "2) Carbon", "3) Nitrogen", "4) Oxygen"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Polymers: Vulcanization",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_281",
        "actual_question": "Buna-S is a copolymer of 1,3-butadiene and",
        "options": ["1) Styrene", "2) Acrylonitrile", "3) Isoprene", "4) Chloroprene"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Polymers: Buna-S Composition",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_282",
        "actual_question": "The catalyst used in Haber's process for ammonia synthesis is",
        "options": ["1) Finely divided iron", "2) V₂O₅", "3) Pt", "4) MnO₂"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "p-Block Elements: Haber Process",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_283",
        "actual_question": "The number of sp² hybridized carbons in naphthalene (C₁₀H₈) is",
        "options": ["1) 10", "2) 8", "3) 6", "4) 4"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Hydrocarbons: Hybridization in Naphthalene",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_284",
        "actual_question": "The reaction of acetaldehyde with HCN gives a product which on hydrolysis yields",
        "options": ["1) Lactic acid", "2) Acetic acid", "3) Oxalic acid", "4) Citric acid"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Aldehydes & Ketones: Cyanohydrin Reaction",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_285",
        "actual_question": "Antihistamines are drugs that are used to treat",
        "options": ["1) Allergies", "2) Depression", "3) Cancer", "4) Diabetes"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Chemistry in Everyday Life: Antihistamines",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_286",
        "actual_question": "The crystal field stabilization energy (CFSE) is maximum for",
        "options": ["1) Strong field octahedral complexes", "2) Weak field tetrahedral complexes", "3) Square planar complexes", "4) Free ions"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Coordination Compounds: CFSE",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_CHEM_287",
        "actual_question": "Concentrated HNO₃ oxidizes sulphur to",
        "options": ["1) H₂SO₄", "2) SO₂", "3) SO₃", "4) H₂S"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "p-Block Elements: Oxidizing Action of HNO₃",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_288",
        "actual_question": "The correct order of acidity of oxides is",
        "options": ["1) Cl₂O₇ > SO₃ > P₂O₅ > Al₂O₃", "2) Al₂O₃ > P₂O₅ > SO₃ > Cl₂O₇", "3) SO₃ > Cl₂O₇ > P₂O₅ > Al₂O₃", "4) P₂O₅ > SO₃ > Cl₂O₇ > Al₂O₃"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "p-Block Elements: Oxide Acidity Order",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_CHEM_289",
        "actual_question": "In electrophilic aromatic substitution, −OCH₃ group is",
        "options": ["1) ortho, para-directing activating group", "2) meta-directing activating group", "3) ortho, para-directing deactivating group", "4) meta-directing deactivating group"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Organic Chemistry: Directing Groups in EAS",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_290",
        "actual_question": "Acetal formation from an aldehyde involves reaction with",
        "options": ["1) Excess alcohol in acid medium", "2) Grignard reagent", "3) HCN", "4) NaHSO₃"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Aldehydes & Ketones: Acetal Formation",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_291",
        "actual_question": "Decarboxylation of sodium acetate with soda lime gives",
        "options": ["1) Methane", "2) Ethane", "3) Ethylene", "4) Acetic acid"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Carboxylic Acids: Decarboxylation",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_292",
        "actual_question": "The reaction of an ester with an amine to form an amide is called",
        "options": ["1) Aminolysis", "2) Hydrolysis", "3) Esterification", "4) Saponification"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Carboxylic Acids: Aminolysis",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_293",
        "actual_question": "The pH of a 10⁻⁸ M HCl solution is approximately",
        "options": ["1) 6.96", "2) 8", "3) 7", "4) 6"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Ionic Equilibrium: Very Dilute Acid pH",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_CHEM_294",
        "actual_question": "Activation energy can be determined using",
        "options": ["1) Arrhenius plot (ln k vs 1/T)", "2) Van't Hoff equation", "3) Nernst equation", "4) Clausius equation"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Chemical Kinetics: Arrhenius Plot",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_295",
        "actual_question": "The conductivity of a solution increases with",
        "options": ["1) Increase in temperature", "2) Decrease in temperature", "3) Addition of non-electrolyte", "4) Decrease in concentration"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Electrochemistry: Conductivity and Temperature",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_296",
        "actual_question": "Peptide bond is formed between two amino acids by",
        "options": ["1) Condensation reaction (loss of H₂O)", "2) Addition reaction", "3) Substitution reaction", "4) Oxidation reaction"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Biomolecules: Peptide Bond Formation",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_297",
        "actual_question": "Cellulose is a polymer of",
        "options": ["1) β-D-glucose", "2) α-D-glucose", "3) Fructose", "4) Ribose"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Biomolecules: Cellulose",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_298",
        "actual_question": "The enzyme that catalyzes the hydrolysis of starch is",
        "options": ["1) Amylase", "2) Lipase", "3) Pepsin", "4) Trypsin"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Biomolecules: Enzymes",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_299",
        "actual_question": "In Ellingham diagram, the metal oxide that is most easily reduced is the one with",
        "options": ["1) Highest ΔG° value (top of diagram)", "2) Lowest ΔG° value", "3) Zero ΔG°", "4) Most negative ΔG°"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Metallurgy: Ellingham Diagram",
        "difficulty_tag": "Difficult"
    },
    {
        "question_id": "EAMCET_CHEM_300",
        "actual_question": "The product of Kolbe's electrolysis of potassium acetate is",
        "options": ["1) Ethane", "2) Methane", "3) Acetic acid", "4) Ethanol"],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Electrochemistry: Kolbe's Electrolysis",
        "difficulty_tag": "Medium"
    },
]


def upload():
    print(f"Uploading {len(questions)} questions to reach targets...")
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
