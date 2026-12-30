# CareerMatch

Smart Career Recommendation and Skill Gap Analysis System using Linear Algebra and Theory of Equations.

## Run it
    pip install -r requirements.txt
    streamlit run app.py

The app opens at http://localhost:8501. Needs Python 3.10 or newer.

## Files
| File | Purpose |
|---|---|
| app.py | Web interface and charts |
| career_math.py | All the mathematics |
| careers.json | Career profiles (edit to add careers) |
| test_career_math.py, test_app.py | Tests (`pip install pytest`, then `pytest`) |

## Modules used
- **Module 1:** skill ratings as scalars and vectors; Euclidean distance.
- **Module 2:** six standard basis vectors, dimension 6, linear combination.
- **Module 7:** quadratic equation, discriminant, roots and Vieta's formulas for skill improvement.
- **Step 5:** the growth planner pairs its match calculation with skill-specific practice ideas and a first milestone.

No matrices and no machine learning.

## The improvement equation
With g = career rating − your rating, R = squared differences of the other five skills, and
D = ((1 − M/100) × 10√6)² for a desired match M:

    (g − x)² + R = D   ⇒   x² − 2gx + (g² + R − D) = 0

so α + β = 2g and αβ = g² + R − D. The match is at least M for any x between the roots.

## Viva questions
- **Dimension?** Six. **Basis?** The six standard unit vectors.
- **Why quadratics?** Squared distance is quadratic in the improvement x.
- **Negative discriminant?** Improving that one skill cannot reach the target.
- **Two roots, which one?** The smallest non-negative improvement that keeps the rating at 10 or below.
- **Limitation?** Ratings are self-reported and career profiles are made up for demonstration.
  Ratings above a profile also lower the match, because distance counts differences in both directions.
