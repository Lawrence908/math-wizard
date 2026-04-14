# Math Wizard

*By Chris Lawrence*

An interactive Jupyter notebook platform for learning math from **grade 3 through university**. Each notebook pairs visual, interactive widgets with practice problems, covering everything from basic multiplication to linear algebra.

Built as a study tool and teaching aid for students, parents, and educators.

**No install required** -- every notebook has an "Open in Colab" button to run directly in your browser.

---

## Previews

<table>
<tr>
<td align="center"><b>Grid transformation: rotation</b><br><img src="assets/grid_transform_rotation.gif" width="280" alt="Coordinate grid smoothly rotating 90 degrees under matrix multiplication"></td>
<td align="center"><b>Grid transformation: shear</b><br><img src="assets/grid_transform_shear.gif" width="280" alt="Coordinate grid deforming under a horizontal shear matrix"></td>
<td align="center"><b>Taylor series convergence</b><br><img src="assets/taylor_series.gif" width="340" alt="Taylor polynomial approximations to sin(x) building from order 1 to order 13"></td>
</tr>
</table>

---

## Find Your Level

| Level | Grades | Notebooks | Package | Go |
|-------|--------|-----------|---------|-----|
| Elementary | 3-7 | 67 | `elemutils` | [Jump to Elementary](#elementary-grades-3-7) |
| Secondary | 8-12 | 30 | `secutils` | [Jump to Secondary](#secondary-grades-8-12) |
| University: Linear Algebra | 18+ | 16 | `lautils` | [Jump to Linear Algebra](#university-linear-algebra) |
| University: Calculus 2 | 18+ | 13 | `calc2utils` | [Jump to Calculus 2](#university-calculus-2) |
| University: Discrete Math | 18+ | 9 | `discreteutils` | [Jump to Discrete Math](#university-discrete-mathematics) |

---

## Quick Start

### Run in Google Colab (no install)

Click any "Open in Colab" badge below. The first cell automatically clones this repo and installs dependencies. Nothing to install on your machine.

> Some interactive widgets (ipympl sliders) have limited support in Colab. For the full interactive experience, run locally with JupyterLab.

### Run Locally (full experience)

**Prerequisites:** Python 3.10+ and pip.

```bash
git clone https://github.com/Lawrence908/math-wizard.git
cd math-wizard
./setup.sh
source .venv/bin/activate
jupyter lab
```

Then navigate into any subject's `notebooks/` folder.

To install a single subject package without the full setup script:

```bash
pip install -e .                                          # mathcore (shared core)
pip install -e subjects/elementary                        # elemutils
pip install -e subjects/secondary                         # secutils
pip install -e subjects/university/linear-algebra         # lautils
pip install -e subjects/university/calculus2              # calc2utils
pip install -e subjects/university/discrete               # discreteutils
```

---

## Elementary (Grades 3-7)

Visual, colorful notebooks for ages 8-13. Short text, large visuals, integer sliders, and multiple-choice quizzes with encouraging feedback. Designed to be navigated by a child with light parent support.

### Grade 3

| Notebook | Colab | Topics |
|----------|-------|--------|
| **3.1** Multiplication as Groups | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/elementary/notebooks/grade3_multiplication/3_1_multiplication_as_groups.ipynb) | Arrays, dot groups, repeated addition |
| **3.2** Multiplication Table Explorer | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/elementary/notebooks/grade3_multiplication/3_2_multiplication_table_explorer.ipynb) | Times table patterns, skip counting |
| **3.3** Multiplication Word Problems | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/elementary/notebooks/grade3_multiplication/3_3_word_problems.ipynb) | Applied multiplication, problem setup |
| **3.4** Division as Sharing | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/elementary/notebooks/grade3_division/3_4_division_as_sharing.ipynb) | Equal groups, fair sharing, remainders |
| **3.5** Multiplication and Division Connection | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/elementary/notebooks/grade3_division/3_5_multiplication_division_connection.ipynb) | Fact families, inverse operations |
| **3.6** What is a Fraction? | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/elementary/notebooks/grade3_fractions/3_6_what_is_a_fraction.ipynb) | Part/whole, fraction bars, pizza models |
| **3.7** Equivalent Fractions | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/elementary/notebooks/grade3_fractions/3_7_equivalent_fractions.ipynb) | Visual equivalence, simplifying |
| **3.8** Place Value, Addition and Subtraction | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/elementary/notebooks/grade3_number/3_8_place_value_addition_subtraction.ipynb) | Hundreds/tens/ones, regrouping |

### Grade 4

| Notebook | Colab | Topics |
|----------|-------|--------|
| **4.1** Multi-Digit Multiplication | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/elementary/notebooks/grade4_arithmetic/4_1_multi_digit_multiplication.ipynb) | Area model, standard algorithm |
| **4.2** Long Division | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/elementary/notebooks/grade4_arithmetic/4_2_long_division.ipynb) | Step-by-step long division, remainders |
| **4.3** Factors and Multiples | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/elementary/notebooks/grade4_arithmetic/4_3_factors_and_multiples.ipynb) | Factor pairs, prime/composite, LCM/GCF |
| **4.4** Adding and Subtracting Fractions | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/elementary/notebooks/grade4_fractions/4_4_adding_subtracting_fractions.ipynb) | Common denominators, bar model |
| **4.5** Mixed Numbers | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/elementary/notebooks/grade4_fractions/4_5_mixed_numbers.ipynb) | Improper fractions, conversion |
| **4.6** Multiplying Fractions | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/elementary/notebooks/grade4_fractions/4_6_multiplying_fractions.ipynb) | Area model for fraction multiplication |
| **4.7** Area and Perimeter | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/elementary/notebooks/grade4_arithmetic/4_7_area_and_perimeter.ipynb) | Rectangle area, perimeter, composite shapes |

### Grade 5

| Notebook | Colab | Topics |
|----------|-------|--------|
| **5.1** Decimals and Place Value | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/elementary/notebooks/grade5_decimals/5_1_decimals_and_place_value.ipynb) | Tenths/hundredths/thousandths, number line |
| **5.2** Adding and Subtracting Decimals | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/elementary/notebooks/grade5_decimals/5_2_adding_subtracting_decimals.ipynb) | Alignment, regrouping with decimals |
| **5.3** Multiplying Decimals | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/elementary/notebooks/grade5_decimals/5_3_multiplying_decimals.ipynb) | Estimation, place value shifts |
| **5.4** Fractions and Decimals | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/elementary/notebooks/grade5_fractions/5_4_fractions_and_decimals.ipynb) | Converting between representations |
| **5.5** Order of Operations | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/elementary/notebooks/grade5_algebra_intro/5_5_order_of_operations.ipynb) | BEDMAS, brackets, expression evaluation |
| **5.6** Patterns and Variables | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/elementary/notebooks/grade5_algebra_intro/5_6_patterns_and_variables.ipynb) | Input/output tables, algebraic thinking |
| **5.7** Dividing Decimals | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/elementary/notebooks/grade5_decimals/5_7_dividing_decimals.ipynb) | Long division with decimals, estimation |

### Grade 6

| Notebook | Colab | Topics |
|----------|-------|--------|
| **6.1** Integers | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/elementary/notebooks/grade6_integers/6_1_integers.ipynb) | Number line, positive/negative, opposites |
| **6.2** Ratios and Rates | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/elementary/notebooks/grade6_proportional/6_2_ratios_and_rates.ipynb) | Part-to-part and part-to-whole ratios, unit rate |
| **6.3** Percentages | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/elementary/notebooks/grade6_proportional/6_3_percentages.ipynb) | Percent bar, finding percent of a number |
| **6.4** Dividing Fractions | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/elementary/notebooks/grade6_fractions/6_4_dividing_fractions.ipynb) | Keep-change-flip, visual interpretation |
| **6.5** Area of Triangles and Parallelograms | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/elementary/notebooks/grade6_geometry/6_5_area_triangles_parallelograms.ipynb) | Formula derivation, interactive shapes |
| **6.7** Volume of Rectangular Prisms | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/elementary/notebooks/grade6_geometry/6_7_volume_rectangular_prisms.ipynb) | Layer model, l x w x h |
| **6.8** Coordinate Plane | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/elementary/notebooks/grade6_geometry/6_8_coordinate_plane.ipynb) | Four quadrants, plotting, reflections |

### Grade 7

| Notebook | Colab | Topics |
|----------|-------|--------|
| **7.1** Integer Operations | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/elementary/notebooks/grade7_number/7_1_integer_operations.ipynb) | Adding, subtracting, multiplying negatives |
| **7.2** Fraction Operations | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/elementary/notebooks/grade7_number/7_2_fraction_operations.ipynb) | All four operations with fractions |
| **7.3** Decimal Operations | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/elementary/notebooks/grade7_number/7_3_decimal_operations.ipynb) | All four operations with decimals |
| **7.4** Circles | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/elementary/notebooks/grade7_geometry/7_4_circles.ipynb) | Circumference, area, pi visualization |
| **7.5** Linear Relations | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/elementary/notebooks/grade7_algebra/7_5_linear_relations.ipynb) | Tables of values, graphing lines, slope intro |
| **7.6** Probability and Data | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/elementary/notebooks/grade7_data/7_6_probability_and_data.ipynb) | Theoretical vs experimental probability, bar/circle graphs |
| **7.7** Percent Applications | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/elementary/notebooks/grade7_proportional/7_7_percent_applications.ipynb) | Discounts, tax, tips, percent change |

---

## Secondary (Grades 8-12)

Academic notebooks for ages 13-18. Function plotters with adjustable parameters, dynamic graphs, and step-by-step symbolic solvers. Follows the BC grades 8-12 mathematics curriculum.

### Grade 8

| Notebook | Colab | Topics |
|----------|-------|--------|
| **8.1** Square Roots | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/secondary/notebooks/grade8_number/8_1_square_roots.ipynb) | Perfect squares, estimation, number line |
| **8.2** Pythagorean Theorem | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/secondary/notebooks/grade8_geometry/8_2_pythagorean_theorem.ipynb) | Visual proof, finding missing sides |
| **8.3** Surface Area and Volume | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/secondary/notebooks/grade8_geometry/8_3_surface_area_volume.ipynb) | Prisms, cylinders, nets |
| **8.4** Linear Equations | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/secondary/notebooks/grade8_algebra/8_4_linear_equations.ipynb) | Solving one- and two-step equations |
| **8.5** Percents (Advanced) | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/secondary/notebooks/grade8_number/8_5_percents_advanced.ipynb) | Percent increase/decrease, compound interest intro |
| **8.6** Probability | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/secondary/notebooks/grade8_data/8_6_probability.ipynb) | Sample space, tree diagrams, complement |

### Grade 9

| Notebook | Colab | Topics |
|----------|-------|--------|
| **9.1** Rational Numbers | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/secondary/notebooks/grade9_number/9_1_rational_numbers.ipynb) | Operations on fractions and decimals, number sets |
| **9.2** Exponents and Powers | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/secondary/notebooks/grade9_number/9_2_exponents_powers.ipynb) | Exponent laws, zero/negative exponents |
| **9.3** Polynomials (Introduction) | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/secondary/notebooks/grade9_algebra/9_3_polynomials_intro.ipynb) | Terms, degree, adding/subtracting polynomials |
| **9.4** Linear Relations | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/secondary/notebooks/grade9_algebra/9_4_linear_relations.ipynb) | Slope-intercept form, graphing, slope as rate |
| **9.5** Linear Inequalities | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/secondary/notebooks/grade9_algebra/9_5_linear_inequalities.ipynb) | Solving, graphing on number line, sign flipping |
| **9.6** Similarity and Scale | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/secondary/notebooks/grade9_geometry/9_6_similarity_scale.ipynb) | Scale factors, similar triangles, proportions |

### Grade 10

| Notebook | Colab | Topics |
|----------|-------|--------|
| **10.1** Real Numbers and Exponents | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/secondary/notebooks/grade10_algebra/10_1_real_numbers_exponents.ipynb) | Radicals, rational exponents, scientific notation |
| **10.2** Polynomials and Factoring | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/secondary/notebooks/grade10_algebra/10_2_polynomials_factoring.ipynb) | GCF, difference of squares, trinomials |
| **10.3** Relations and Functions | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/secondary/notebooks/grade10_functions/10_3_relations_functions.ipynb) | Domain, range, function notation, vertical line test |
| **10.4** Linear Functions | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/secondary/notebooks/grade10_functions/10_4_linear_functions.ipynb) | Slope, intercepts, forms of the linear equation |
| **10.5** Systems of Linear Equations | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/secondary/notebooks/grade10_functions/10_5_systems_linear_equations.ipynb) | Substitution, elimination, graphical interpretation |
| **10.6** Trigonometry (Introduction) | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/secondary/notebooks/grade10_trigonometry/10_6_trigonometry_intro.ipynb) | SOH-CAH-TOA, solving right triangles |

### Grade 11

| Notebook | Colab | Topics |
|----------|-------|--------|
| **11.1** Sequences and Series | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/secondary/notebooks/grade11_algebra/11_1_sequences_series.ipynb) | Arithmetic and geometric sequences, sigma notation |
| **11.2** Quadratic Functions | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/secondary/notebooks/grade11_functions/11_2_quadratic_functions.ipynb) | Vertex form, transformations, graphing |
| **11.3** Quadratic Equations | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/secondary/notebooks/grade11_functions/11_3_quadratic_equations.ipynb) | Factoring, completing the square, quadratic formula |
| **11.4** Radical Expressions | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/secondary/notebooks/grade11_algebra/11_4_radical_expressions.ipynb) | Simplifying, operations, rationalizing |
| **11.5** Rational Expressions | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/secondary/notebooks/grade11_algebra/11_5_rational_expressions.ipynb) | Simplifying, multiplying, adding, excluded values |
| **11.6** Trigonometry (Extended) | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/secondary/notebooks/grade11_trigonometry/11_6_trigonometry_extended.ipynb) | Sine/cosine rule, ambiguous case, unit circle intro |

### Grade 12

| Notebook | Colab | Topics |
|----------|-------|--------|
| **12.1** Function Transformations | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/secondary/notebooks/grade12_functions/12_1_function_transformations.ipynb) | Translations, reflections, stretches, f(x) slider |
| **12.2** Polynomial and Rational Functions | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/secondary/notebooks/grade12_functions/12_2_polynomial_rational_functions.ipynb) | End behavior, asymptotes, graphing |
| **12.3** Exponential Functions | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/secondary/notebooks/grade12_functions/12_3_exponential_functions.ipynb) | Growth/decay, base-e, applications |
| **12.4** Logarithmic Functions | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/secondary/notebooks/grade12_functions/12_4_logarithmic_functions.ipynb) | Log laws, inverse of exponential, solving equations |
| **12.5** Trig Functions and Identities | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/secondary/notebooks/grade12_trigonometry/12_5_trig_functions_identities.ipynb) | Sine/cosine graphs, amplitude/period, Pythagorean identity |
| **12.6** Permutations and Combinations | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/secondary/notebooks/grade12_combinatorics/12_6_permutations_combinations.ipynb) | Fundamental counting principle, nPr, nCr, Pascal's triangle |

---

## University: Linear Algebra

Academic notebooks for a full introductory linear algebra course. Maps 1:1 to lecture sections of Poole, *Linear Algebra: A Modern Introduction, 4th ed.* Works as both a self-study tool and live lecture demonstration.

### Chapter 1: Vectors

| Notebook | Colab | Topics |
|----------|-------|--------|
| **1.1** Geometry and Algebra of Vectors | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/linear-algebra/blob/main/notebooks/ch1_vectors/1_1_geometry_algebra_of_vectors.ipynb) | Vector addition (parallelogram rule), scalar multiplication, linear combinations |
| **1.2** Length and Angle: The Dot Product | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/linear-algebra/blob/main/notebooks/ch1_vectors/1_2_length_angle_dot_product.ipynb) | Dot product, angle visualization, orthogonality, projection decomposition |
| **1.3** Lines and Planes | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/linear-algebra/blob/main/notebooks/ch1_vectors/1_3_lines_and_planes.ipynb) | Normal and parametric forms, 3D rotatable planes, intersections |

### Chapter 2: Systems of Linear Equations

| Notebook | Colab | Topics |
|----------|-------|--------|
| **2.1** Introduction to Systems | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/linear-algebra/blob/main/notebooks/ch2_systems/2_1_intro_to_systems.ipynb) | Equation classifier, 2D line intersections, 3D plane geometry |
| **2.2** Gaussian Elimination | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/linear-algebra/blob/main/notebooks/ch2_systems/2_2_gaussian_elimination.ipynb) | Interactive row operations, step-by-step solver with exact fractions, practice mode |
| **2.3** Spanning Sets and Linear Independence | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/linear-algebra/blob/main/notebooks/ch2_systems/2_3_spanning_sets_linear_independence.ipynb) | Span visualizer (R2/R3), independence tester |
| **2.4** Applications | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/linear-algebra/blob/main/notebooks/ch2_systems/2_4_applications.ipynb) | Network flow with interactive free variables, electrical circuits |

### Chapter 3: Matrices

| Notebook | Colab | Topics |
|----------|-------|--------|
| **3.1** Matrix Operations | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/linear-algebra/blob/main/notebooks/ch3_matrices/3_1_matrix_operations.ipynb) | Matrix anatomy, addition, matrix-vector product, multiplication |
| **3.2** Matrix Algebra | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/linear-algebra/blob/main/notebooks/ch3_matrices/3_2_matrix_algebra.ipynb) | AB vs BA explorer, matrix powers, special matrices |
| **3.3** The Inverse of a Matrix | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/linear-algebra/blob/main/notebooks/ch3_matrices/3_3_inverse_of_a_matrix.ipynb) | 2x2 formula, row reduction stepper, determinant link |
| **3.5** Subspaces, Basis, Dimension and Rank | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/linear-algebra/blob/main/notebooks/ch3_matrices/3_5_subspaces_basis_dimension_rank.ipynb) | Column/null space visualizer, rank-nullity theorem |
| **3.6** Linear Transformations | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/linear-algebra/blob/main/notebooks/ch3_matrices/3_6_linear_transformations.ipynb) | Animated grid deformations, transformation gallery, shape transforms, composition |
| **3.7** Applications | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/linear-algebra/blob/main/notebooks/ch3_matrices/3_7_applications_markov_population.ipynb) | Markov chain simulator, steady-state convergence, Leslie population model |

### Chapter 4: Eigenvalues and Eigenvectors

| Notebook | Colab | Topics |
|----------|-------|--------|
| **4.1** Eigenvalues and Eigenvectors | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/linear-algebra/blob/main/notebooks/ch4_eigen/4_1_eigenvalues_eigenvectors.ipynb) | Eigenvector hunter, eigenspace overlay on grid transformations |
| **4.2** Determinants | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/linear-algebra/blob/main/notebooks/ch4_eigen/4_2_determinants.ipynb) | Parallelogram area, 3D parallelepiped volume, cofactor expansion |
| **4.3** Eigenvalues of n x n Matrices | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/linear-algebra/blob/main/notebooks/ch4_eigen/4_3_eigen_nxn_matrices.ipynb) | Characteristic polynomial, algebraic vs geometric multiplicity, diagonalization |

---

## University: Calculus 2

Interactive notebooks for a second-semester calculus course. Covers integration techniques, applications of integrals, and infinite series, with live plots showing areas, volumes, and partial sums updating as parameters change.

### Section 1: Integrals

| Notebook | Colab | Topics |
|----------|-------|--------|
| **1.1** Definite Integrals and the Fundamental Theorem | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/university/calculus2/notebooks/section1_integrals/1_1_definite_integrals_ftc.ipynb) | Riemann sums, FTC parts 1 and 2, area under a curve |
| **1.2** Integration by Substitution | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/university/calculus2/notebooks/section1_integrals/1_2_substitution.ipynb) | u-substitution, change of variables, definite integrals |

### Section 2: Techniques of Integration

| Notebook | Colab | Topics |
|----------|-------|--------|
| **2.1** Integration by Parts | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/university/calculus2/notebooks/section2_techniques/2_1_integration_by_parts.ipynb) | IBP formula, LIATE rule, tabular method |
| **2.2** Trigonometric Substitution | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/university/calculus2/notebooks/section2_techniques/2_2_trig_substitution.ipynb) | sin/tan/sec substitutions, completing the square |
| **2.3** Partial Fractions | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/university/calculus2/notebooks/section2_techniques/2_3_partial_fractions.ipynb) | Decomposition, distinct/repeated/irreducible factors |
| **2.4** Numerical Integration and Improper Integrals | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/university/calculus2/notebooks/section2_techniques/2_4_numerical_improper.ipynb) | Midpoint/trapezoid/Simpson rules, convergence of improper integrals |

### Section 3: Applications

| Notebook | Colab | Topics |
|----------|-------|--------|
| **3.1** Area Between Curves | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/university/calculus2/notebooks/section3_applications/3_1_area_between_curves.ipynb) | Integrating with respect to x and y, region setup |
| **3.2** Volumes | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/university/calculus2/notebooks/section3_applications/3_2_volumes.ipynb) | Disk/washer method, shell method, 3D cross-section animation |
| **3.3** Arc Length, Hydrostatic Pressure and ODEs | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/university/calculus2/notebooks/section3_applications/3_3_arc_length_hydrostatic_ode.ipynb) | Arc length formula, separable ODEs, initial value problems |

### Section 4: Sequences and Series

| Notebook | Colab | Topics |
|----------|-------|--------|
| **4.1** Sequences and Series | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/university/calculus2/notebooks/section4_series/4_1_sequences_series.ipynb) | Limit of a sequence, partial sums, geometric series |
| **4.2** Convergence Tests | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/university/calculus2/notebooks/section4_series/4_2_convergence_tests.ipynb) | Integral, comparison, limit comparison, alternating series tests |
| **4.3** Ratio/Root Tests and Power Series | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/university/calculus2/notebooks/section4_series/4_3_ratio_root_power_series.ipynb) | Ratio and root tests, radius of convergence, interval of convergence |
| **4.4** Taylor and Maclaurin Series | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/university/calculus2/notebooks/section4_series/4_4_taylor_maclaurin.ipynb) | Taylor polynomial approximations, common Maclaurin series, error bounds |

---

## University: Discrete Mathematics

Interactive notebooks for an introductory discrete mathematics and combinatorics course. Graph theory notebooks use NetworkX for live graph rendering; combinatorics notebooks animate counting arguments and set relationships.

### Part A: Combinatorics

| Notebook | Colab | Topics |
|----------|-------|--------|
| **1.1** Lists and Counting | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/university/discrete/notebooks/partA_combinatorics/1_1_lists_counting.ipynb) | Multiplication principle, permutations, combinations |
| **1.2** Relations, Equivalence and Partitions | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/university/discrete/notebooks/partA_combinatorics/1_2_relations_equivalence_partitions.ipynb) | Reflexive/symmetric/transitive, equivalence classes, set partitions |
| **1.3** Combinatorial Proof | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/university/discrete/notebooks/partA_combinatorics/1_3_combinatorial_proof.ipynb) | Double-counting arguments, bijective proofs, algebraic vs combinatorial identity verification |
| **1.4** Binomial Coefficients and Multisets | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/university/discrete/notebooks/partA_combinatorics/1_4_binomial_multisets.ipynb) | Pascal's triangle, binomial theorem, stars-and-bars |
| **1.5** Inclusion-Exclusion and Pigeonhole | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/university/discrete/notebooks/partA_combinatorics/1_5_inclusion_exclusion_pigeonhole.ipynb) | PIE formula, Venn diagram visualizer, pigeonhole applications |

### Part B: Graph Theory

| Notebook | Colab | Topics |
|----------|-------|--------|
| **2.1** Graph Fundamentals and Subgraphs | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/university/discrete/notebooks/partB_graphs/2_1_graph_fundamentals_subgraphs.ipynb) | Vertices, edges, degree, adjacency, subgraphs, isomorphism |
| **2.2** Connectivity and Trees | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/university/discrete/notebooks/partB_graphs/2_2_connectivity_trees.ipynb) | Paths, cycles, connected components, spanning trees, BFS/DFS |
| **2.3** Graph Colouring and Planar Graphs | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/university/discrete/notebooks/partB_graphs/2_3_colouring_planar.ipynb) | Chromatic number, greedy colouring, Euler's formula, planarity |
| **2.4** Partially Ordered Sets | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/subjects/university/discrete/notebooks/partB_graphs/2_4_posets.ipynb) | Hasse diagrams, chains, antichains, Dilworth's theorem |

---

## Project Structure

```
math-wizard/
├── mathcore/                   # Shared utilities (all subjects)
│   ├── plotting.py             # Number lines, grids, axes, big number displays
│   ├── widgets.py              # Quiz widgets, multiple choice, timed drills
│   ├── styles.py               # Kid-friendly and academic color palettes
│   └── notebook.py             # Colab detection and setup helpers
│
├── subjects/
│   ├── elementary/             # Grades 3-7 (BC elementary K-7)
│   │   ├── elemutils/          # Arithmetic, fractions, decimals, integers, ratios,
│   │   │                       #   percentages, geometry, algebra, patterns, games
│   │   └── notebooks/          # 67 notebooks, organized by grade
│   │
│   ├── secondary/              # Grades 8-12 (BC secondary)
│   │   ├── secutils/           # Algebra, functions, trigonometry, combinatorics
│   │   └── notebooks/          # 30 notebooks, organized by grade
│   │
│   └── university/
│       ├── linear-algebra/
│       │   ├── lautils/        # Matrix transforms, Gaussian elimination, Markov chains
│       │   ├── notebooks/      # 16 notebooks (Chapters 1-4)
│       │   └── lectures/       # Course PDF slides
│       ├── calculus2/
│       │   ├── calc2utils/     # Integration, series, and applications utilities
│       │   ├── notebooks/      # 13 notebooks (4 sections)
│       │   └── lectures/
│       └── discrete/
│           ├── discreteutils/  # Combinatorics, relations, and graph theory utilities
│           ├── notebooks/      # 9 notebooks (combinatorics + graph theory)
│           └── lectures/
│
├── pyproject.toml              # mathcore package definition
├── requirements.txt
└── setup.sh                    # Creates .venv, installs all packages in editable mode
```

After `./setup.sh`, notebooks can `import mathcore`, `import elemutils`, `import secutils`, `import lautils`, `import calc2utils`, and `import discreteutils` from any depth without `sys.path` hacks.

---

## Search by Topic

Looking for a specific concept? See [CURRICULUM.md](CURRICULUM.md) for a complete topic index organized by grade level (Ctrl+F for "fractions", "quadratic", "eigenvector", etc.).

---

## Tech Stack

- **Python 3.10+**
- **NumPy** -- numerical computation
- **Matplotlib + ipympl** -- interactive 2D/3D plotting
- **ipywidgets** -- sliders, buttons, interactive controls
- **SymPy** -- exact symbolic computation (fractions, characteristic polynomials)
- **Plotly** -- 3D interactive visualizations
- **SciPy** -- supplementary linear algebra routines
- **NetworkX** -- graph construction and algorithms (discrete math)
- **JupyterLab** -- primary notebook environment

---

## Tips for Parents and Teachers

- **Elementary notebooks** use short sentences, big colorful visuals (pizza slices, apple groups, dot arrays), integer sliders, and multiple-choice quizzes with encouraging feedback. Designed for a child to navigate with light adult support.
- **Match to your child's current lesson** using [CURRICULUM.md](CURRICULUM.md): Ctrl+F for "multiplication", "fractions", or "equivalent" to find the right notebook.
- **Secondary notebooks** work well as classroom supplements: adjust a slider to demonstrate how changing a coefficient transforms a parabola, or step through a system of equations geometrically.
- **University notebooks** are designed for live lecture demonstration. The animated grid transformation and eigenvector hunter work well on a projector.

## Tips for Students

- **Start anywhere** -- each notebook is self-contained. Jump to the topic you are studying.
- **Experiment** -- change the inputs, move the sliders, try edge cases. Breaking things is learning.
- **Read the markdown cells** -- they explain the concept before each interactive section.
- **Try the practice problems** -- at the end of each notebook with instant feedback.

---

## Contributing

This is an open project: contributions welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) for the full guide, including the notebook template, Colab setup conventions, and how to update the curriculum index.

To add a grade level, subject area, or extra notebooks: create a package under `subjects/<level>/`, add its `pyproject.toml`, model notebooks on the existing ones, wire the package into `setup.sh`, and update [CURRICULUM.md](CURRICULUM.md).

See [ROADMAP.md](ROADMAP.md) for planned additions and open items, including Calculus 1, secondary statistics notebooks, and a Jupyter Book deployment.

## Acknowledgments

Created by Chris Lawrence with AI assistance using [Claude Code](https://claude.ai/claude-code).

## License

MIT License -- see [LICENSE](LICENSE) for details.
