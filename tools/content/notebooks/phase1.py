import os as _os, sys as _sys
_HERE = _os.path.dirname(_os.path.abspath(__file__))
ROOT = _os.environ.get('RGL_ROOT') or _os.path.abspath(_os.path.join(_HERE, '..', '..', '..'))
WORK = _os.environ.get('RGL_WORK') or _os.path.join(ROOT, '.content-work')
_sys.path.insert(0, _os.path.join(_HERE, '..', 'lib'))
import sys
from nb import build

OUT = ROOT + '/notebooks/phase-1/'
SITE = 'https://agenticforze.github.io/AI-Regenesis-Learn/docs/ai-ml-foundations/'


def intro(ch, slug, title, does, minutes):
    items = '\n'.join(f'- {d}' for d in does)
    return ('md', f"""# {ch} Hands-on: {title}

Part of **Regenesis Learn** · Phase 1 · [Chapter {ch}]({SITE}{slug})

**What you'll do**
{items}

**Time:** about {minutes} minutes. Run each cell in order with **Shift + Enter**. Nothing to install: everything used here comes with Google Colab.""")


def wrap(text):
    return ('md', text)


which = sys.argv[1:] or ['1.2', '1.3', '1.4', '1.5', '1.6', '1.7', '1.8', '1.9']

# ---------------------------------------------------------------- 1.2
if '1.2' in which:
    build(OUT + '1-2-rules-vs-learning.ipynb', [
        intro('1.2', '1-2-taxonomy-of-ai', 'A hand-written rule vs. a learned model',
              ['Make 5,000 synthetic card transactions, about 2% of them fraud',
               'Catch fraud with a rule you write yourself',
               'Let a decision tree learn its own rule from the same data',
               'Compare how many frauds each one catches'], 10),
        wrap("## 1. Make the data\nEach transaction has an amount, the hour of day, whether it was abroad, and how many purchases the card made in the last hour. Fraud is more likely at night, abroad and in quick bursts — but no single signal gives it away."),
        ('code', """import numpy as np, pandas as pd
rng = np.random.default_rng(7)
n = 5000
df = pd.DataFrame({
    'amount': rng.gamma(2.0, 40, n).round(2),
    'hour': rng.integers(0, 24, n),
    'abroad': rng.random(n) < 0.08,
    'tx_last_hour': rng.poisson(1.0, n),
})
risk = (-6.5 + 0.012 * df.amount + 1.6 * df.abroad
        + 1.2 * ((df.hour < 6) | (df.hour > 22)) + 0.55 * df.tx_last_hour)
df['fraud'] = rng.random(n) < 1 / (1 + np.exp(-risk))
print(f"{len(df)} transactions, {df.fraud.sum()} fraud ({df.fraud.mean():.1%})")
df.head()"""),
        wrap("## 2. Write a rule\nA typical first rule from a fraud analyst: *flag anything over $200 made abroad.*"),
        ('code', """def rule(row):
    return row.amount > 200 and row.abroad

flagged = df.apply(rule, axis=1)
caught = (flagged & df.fraud).sum()
print(f"Rule flags {flagged.sum()} transactions and catches {caught} of {df.fraud.sum()} frauds ({caught / df.fraud.sum():.0%})")"""),
        wrap("## 3. Let a model learn the rule\nWe hold back 30% of the data so the model is graded on transactions it never saw (chapter 1.4 explains why)."),
        ('code', """from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, export_text

X = df[['amount', 'hour', 'abroad', 'tx_last_hour']]
y = df.fraud
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.3, random_state=0, stratify=y)

tree = DecisionTreeClassifier(max_depth=3, class_weight='balanced', random_state=0).fit(X_tr, y_tr)
pred = tree.predict(X_te)
rule_pred = X_te.apply(rule, axis=1)

for name, p in [('Hand-written rule', rule_pred), ('Learned tree', pred)]:
    tp = (p & y_te).sum()
    print(f"{name:18} flags {p.sum():4}  catches {tp:3} of {y_te.sum()} frauds  ({tp / y_te.sum():.0%})")"""),
        wrap("## 4. Read what the model learned\nA shallow tree is still readable. Compare its splits with your rule."),
        ('code', "print(export_text(tree, feature_names=list(X.columns)))"),
        wrap("""## What to notice
- The rule is easy to explain but misses most fraud, because fraud rarely looks like one clean pattern.
- The tree catches far more fraud, but it also flags many more good transactions. Chapter 1.6 shows how to weigh that trade-off.
- Neither is "right": the choice depends on the cost of a missed fraud versus an annoyed customer.

## Your turn
1. Change the rule to also flag night-time purchases. How many frauds does it catch now?
2. Change `max_depth=3` to `max_depth=8`. Does the tree get better on the test set, or just more complicated?"""),
    ])

# ---------------------------------------------------------------- 1.3
if '1.3' in which:
    build(OUT + '1-3-supervised-vs-unsupervised.ipynb', [
        intro('1.3', '1-3-ml-foundations', 'Supervised and unsupervised learning on one dataset',
              ['Load 150 iris flowers measured by botanists',
               'Train a classifier using the species labels (supervised)',
               'Hide the labels and let k-means find groups on its own (unsupervised)',
               'Compare the groups it found with the real species'], 10),
        ('code', """from sklearn.datasets import load_iris
import pandas as pd
iris = load_iris(as_frame=True)
X, y = iris.data, iris.target
print(X.shape[0], 'flowers,', X.shape[1], 'measurements each')
print('Species:', list(iris.target_names))
X.head()"""),
        wrap("## 1. Supervised: learn from labeled examples\nThe model sees measurements **and** the right answer, then is tested on flowers it has not seen."),
        ('code', """from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.3, random_state=0, stratify=y)
clf = LogisticRegression(max_iter=1000).fit(X_tr, y_tr)
print(f"Test accuracy: {clf.score(X_te, y_te):.1%} on {len(y_te)} unseen flowers")"""),
        wrap("## 2. Unsupervised: find structure without labels\nNow we throw the species away. k-means only sees the measurements and is asked for 3 groups."),
        ('code', """from sklearn.cluster import KMeans
km = KMeans(n_clusters=3, n_init=10, random_state=0).fit(X)
groups = pd.crosstab(pd.Series(km.labels_, name='group found'),
                     pd.Series(iris.target_names[y], name='real species'))
groups"""),
        ('code', """agree = groups.max(axis=1).sum() / len(X)
print(f"If each group is named after its most common species, {agree:.0%} of flowers land in the right group")"""),
        wrap("""## What to notice
- With labels, the model learns the exact thing we care about and scores well on new flowers.
- Without labels, k-means still finds real structure: one species separates perfectly, the other two overlap.
- Unsupervised learning finds *groups*; a person still has to decide what those groups mean.

## Your turn
1. Ask k-means for 2 groups, then 4. Which species does it merge or split?
2. Train the classifier on only 10% of the data (`test_size=0.9`). How much does accuracy drop?"""),
    ])

# ---------------------------------------------------------------- 1.4
if '1.4' in which:
    build(OUT + '1-4-overfitting.ipynb', [
        intro('1.4', '1-4-core-ml-concepts', 'Watch a model overfit',
              ['Split real medical data into training, validation and test sets',
               'Grow a decision tree from very simple to very complex',
               'Plot training and validation accuracy and find the sweet spot',
               'Use the test set once, at the end, for the honest score'], 10),
        ('code', """from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
data = load_breast_cancer()
X, y = data.data, data.target
# 70% train, 15% validation, 15% test
X_tr, X_rest, y_tr, y_rest = train_test_split(X, y, test_size=0.30, random_state=1, stratify=y)
X_val, X_te, y_val, y_te = train_test_split(X_rest, y_rest, test_size=0.50, random_state=1, stratify=y_rest)
print(f"{len(X)} tumor biopsies -> train {len(X_tr)}, validation {len(X_val)}, test {len(X_te)}")"""),
        wrap("## 1. Grow the tree\n`max_depth` is a **hyperparameter**: you choose it, the model does not learn it. Deeper trees can fit more detail, including noise."),
        ('code', """from sklearn.tree import DecisionTreeClassifier
rows = []
for depth in range(1, 16):
    m = DecisionTreeClassifier(max_depth=depth, random_state=0).fit(X_tr, y_tr)
    rows.append((depth, m.score(X_tr, y_tr), m.score(X_val, y_val)))
for d, tr, va in rows:
    print(f"depth {d:2}  train {tr:.1%}  validation {va:.1%}  gap {tr - va:+.1%}")"""),
        ('code', """import matplotlib.pyplot as plt
d, tr, va = zip(*rows)
plt.plot(d, tr, 'o-', label='training accuracy')
plt.plot(d, va, 's-', label='validation accuracy')
plt.xlabel('tree depth (model complexity)'); plt.ylabel('accuracy'); plt.legend(); plt.grid(alpha=.3)
plt.title('Training keeps improving; validation stops')
plt.show()"""),
        wrap("## 2. Pick the depth with the best validation score, then test once"),
        ('code', """best_depth = max(rows, key=lambda r: (r[2], -r[0]))[0]
final = DecisionTreeClassifier(max_depth=best_depth, random_state=0).fit(X_tr, y_tr)
print(f"Chosen depth: {best_depth}")
print(f"Honest test accuracy: {final.score(X_te, y_te):.1%}  (used once, never for choosing)")"""),
        wrap("""## What to notice
- Training accuracy climbs to 100%: a deep enough tree memorizes every training example.
- Validation accuracy peaks early and then stops improving. Past that point, extra depth only learns noise. That is **overfitting**.
- The gap between training and validation is the warning sign to watch.

## Your turn
1. Change `random_state=1` in the split to another number. Does the best depth change? (This is why chapter 1.4 recommends cross-validation for small datasets.)
2. Replace the tree with `RandomForestClassifier(max_depth=depth)`. Is the gap smaller?"""),
    ])

# ---------------------------------------------------------------- 1.5
if '1.5' in which:
    build(OUT + '1-5-compare-algorithms.ipynb', [
        intro('1.5', '1-5-classical-ml-algorithms', 'Five classic algorithms on one problem',
              ['Use one real dataset: 569 breast tumor biopsies, malignant or benign',
               'Train logistic regression, a decision tree, a random forest, gradient boosting and k-nearest neighbors',
               'Compare their accuracy with 5-fold cross-validation',
               'See which ones can explain their decision'], 10),
        ('code', """from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.neighbors import KNeighborsClassifier
X, y = load_breast_cancer(return_X_y=True)

models = {
    'Logistic regression': make_pipeline(StandardScaler(), LogisticRegression(max_iter=2000)),
    'Decision tree (depth 4)': DecisionTreeClassifier(max_depth=4, random_state=0),
    'Random forest': RandomForestClassifier(n_estimators=300, random_state=0),
    'Gradient boosting': GradientBoostingClassifier(random_state=0),
    'k-nearest neighbors (k=5)': make_pipeline(StandardScaler(), KNeighborsClassifier(5)),
}"""),
        wrap("## 1. Score each one the same way\nEach model is trained and tested 5 times on different slices of the data; we report the average and the spread."),
        ('code', """import time
for name, m in models.items():
    t = time.time()
    s = cross_val_score(m, X, y, cv=5)
    print(f"{name:28} accuracy {s.mean():.1%} ± {s.std():.1%}   ({time.time() - t:.1f}s)")"""),
        wrap("## 2. Which ones can explain themselves?\nLogistic regression gives one weight per measurement. A shallow tree gives readable if-then rules."),
        ('code', """import numpy as np
from sklearn.datasets import load_breast_cancer
names = load_breast_cancer().feature_names
lr = models['Logistic regression'].fit(X, y)
w = lr[-1].coef_[0]
top = np.argsort(-np.abs(w))[:5]
print('Strongest signals in logistic regression (negative pushes towards malignant):')
for i in top:
    print(f"  {names[i]:25} {w[i]:+.2f}")"""),
        wrap("""## What to notice
- On clean tabular data like this, the simple, explainable model is as accurate as the complex ones.
- Ensembles (forest, boosting) usually win on larger, messier tables — at the cost of being harder to explain.
- Scaling matters for logistic regression and k-NN, but not for trees.

## Your turn
1. Remove `StandardScaler()` from the k-NN pipeline. What happens to its accuracy, and why?
2. Add `from sklearn.naive_bayes import GaussianNB` to the dictionary. Where does it rank?"""),
    ])

# ---------------------------------------------------------------- 1.6
if '1.6' in which:
    build(OUT + '1-6-thresholds-and-metrics.ipynb', [
        intro('1.6', '1-6-evaluation-metrics', 'Precision, recall and the decision threshold',
              ['Build the 1,000-transaction confusion matrix from the chapter, by code',
               'See why 98% accuracy can be useless',
               'Train a fraud model and move its threshold',
               'Watch precision and recall trade off'], 10),
        wrap("## 1. The chapter's example, in code"),
        ('code', """TP, FP, FN, TN = 15, 15, 5, 965
total = TP + FP + FN + TN
print(f"accuracy  {(TP + TN) / total:.1%}")
print(f"precision {TP / (TP + FP):.1%}   (of the flagged, how many were fraud)")
print(f"recall    {TP / (TP + FN):.1%}   (of the fraud, how many we caught)")
lazy_acc = (total - (TP + FN)) / total
print(f"A model that never flags anything: accuracy {lazy_acc:.1%}, recall 0%")"""),
        wrap("## 2. A real model and its threshold\nWe make 20,000 synthetic transactions with 2% fraud and train logistic regression. The model outputs a fraud *probability*; the threshold turns it into a yes or no."),
        ('code', """from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import precision_score, recall_score, accuracy_score, roc_auc_score
X, y = make_classification(n_samples=20000, n_features=12, n_informative=6, weights=[0.98], class_sep=1.0, flip_y=0.01, random_state=3)
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.5, random_state=0, stratify=y)
p = LogisticRegression(max_iter=1000).fit(X_tr, y_tr).predict_proba(X_te)[:, 1]
print(f"{y_te.sum()} frauds in {len(y_te)} test transactions;  ROC-AUC {roc_auc_score(y_te, p):.3f}")
for t in [0.5, 0.3, 0.2, 0.1, 0.05]:
    f = p >= t
    print(f"threshold {t:4}: flags {f.sum():4}  precision {precision_score(y_te, f, zero_division=0):5.1%}  recall {recall_score(y_te, f):5.1%}  accuracy {accuracy_score(y_te, f):.1%}")"""),
        ('code', """import numpy as np, matplotlib.pyplot as plt
from sklearn.metrics import precision_recall_curve
pr, rc, th = precision_recall_curve(y_te, p)
plt.plot(rc, pr); plt.xlabel('recall (fraud caught)'); plt.ylabel('precision (flags that were fraud)')
plt.title('Lowering the threshold buys recall with precision'); plt.grid(alpha=.3); plt.show()"""),
        wrap("""## What to notice
- Accuracy barely moves while precision and recall swing a lot: on rare events, accuracy hides what matters.
- Lowering the threshold catches more fraud but flags more good customers. The business decides where to sit.
- ROC-AUC does not depend on the threshold; it measures how well the model *ranks* fraud above non-fraud.

## Your turn
1. Suppose each missed fraud costs $500 and each false alarm costs $5 of analyst time. Which threshold above is cheapest?
2. Change `weights=[0.98]` to `[0.5]` (balanced classes). Does accuracy become a fair metric again?"""),
    ])

# ---------------------------------------------------------------- 1.7
if '1.7' in which:
    build(OUT + '1-7-clean-and-prepare-data.ipynb', [
        intro('1.7', '1-7-data-foundations', 'Clean a messy table and build a safe pipeline',
              ['Start from the 10-row messy customer table in the chapter',
               'Remove the duplicate, fix the inconsistent values, handle missing data',
               'Encode categories and scale numbers',
               'Wrap it all in one pipeline so training and serving can never drift apart'], 15),
        ('code', """import pandas as pd, numpy as np
raw = pd.DataFrame({
    'customer_id': [101, 102, 103, 103, 104, 105, 106, 107, 108, 109],
    'plan':        ['Gold', 'silver', 'Silver', 'Silver', 'GOLD', None, 'Bronze', 'bronze', 'Silver', 'Gold'],
    'monthly_spend': [82.5, 41.0, 39.9, 39.9, None, 25.0, 12.0, 15.5, 4200.0, 76.0],
    'tenure_months': [24, 6, 13, 13, 40, 2, 30, 18, 9, None],
    'churned':     [0, 1, 0, 0, 0, 1, 0, 1, 0, 0],
})
raw"""),
        wrap("## 1. Find the problems\nCount what is wrong before fixing anything."),
        ('code', """print('duplicate rows:   ', raw.duplicated().sum())
print('missing values:   ', raw.isna().sum().to_dict())
print('plan spellings:   ', sorted(raw.plan.dropna().unique()))
print('spend range:      ', raw.monthly_spend.min(), 'to', raw.monthly_spend.max())"""),
        wrap("## 2. Fix them\n- drop the exact duplicate (customer 103 appears twice)\n- make plan names consistent\n- treat the $4,200 spend as a data-entry error to investigate, not as a real customer"),
        ('code', """df = raw.drop_duplicates().copy()
df['plan'] = df.plan.str.title()
df['spend_suspect'] = df.monthly_spend > 1000
df.loc[df.spend_suspect, 'monthly_spend'] = np.nan
print(len(raw), '->', len(df), 'rows;  plans now', sorted(df.plan.dropna().unique()))
df"""),
        wrap("## 3. One pipeline for training *and* serving\nThe imputation values, the category list and the scaling are learned from training data once and saved inside the pipeline. Live predictions reuse exactly the same steps, which prevents **training-serving skew**."),
        ('code', """from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.linear_model import LogisticRegression

numeric = ['monthly_spend', 'tenure_months']
categorical = ['plan']
prep = ColumnTransformer([
    ('num', Pipeline([('impute', SimpleImputer(strategy='median', add_indicator=True)),
                      ('scale', StandardScaler())]), numeric),
    ('cat', Pipeline([('impute', SimpleImputer(strategy='constant', fill_value='Unknown')),
                      ('onehot', OneHotEncoder(handle_unknown='ignore'))]), categorical),
])
model = Pipeline([('prep', prep), ('clf', LogisticRegression())])
model.fit(df[numeric + categorical], df.churned)
print('Features the model actually sees:')
print(list(model[0].get_feature_names_out()))"""),
        ('code', """# A live request at serving time: messy spelling, a missing value, a brand-new plan
live = pd.DataFrame({'plan': ['Platinum'], 'monthly_spend': [None], 'tenure_months': [5]})
print(f"churn probability: {model.predict_proba(live)[0, 1]:.2f}  (no crash, same steps as training)")"""),
        wrap("""## What to notice
- Three of the ten rows had a problem, and none of them would have raised an error.
- Missing values got a flag column (`missingindicator_...`): *that* a value is missing can itself be a signal.
- The pipeline handled an unseen plan name and a missing number at serving time without any special code.

## Your turn
1. Remove `.str.title()`. How many plan columns does the one-hot encoder create now?
2. Change the imputer strategy from `median` to `mean`. Why does the $4,200 outlier make `mean` dangerous if you had not removed it?"""),
    ])

# ---------------------------------------------------------------- 1.8
if '1.8' in which:
    build(OUT + '1-8-math-by-hand.ipynb', [
        intro('1.8', '1-8-math-refresher', 'The four math ideas, with numbers',
              ['Compute a dot product and a cosine similarity',
               'Take one gradient-descent step by hand, then a hundred by code',
               "Work through Bayes' rule on a medical test",
               'Check whether a small accuracy gain is real or luck'], 15),
        wrap("## 1. Linear algebra: a prediction is a dot product"),
        ('code', """import numpy as np
x = np.array([2, 1, 3])        # one example: three feature values
w = np.array([0.5, 2, 1])      # the model's weights
print('x · w =', x @ w, '  (2×0.5 + 1×2 + 3×1)')
a, b = np.array([1, 1, 0]), np.array([2, 2, 0])
print('cosine similarity of a and b:', (a @ b) / (np.linalg.norm(a) * np.linalg.norm(b)).round(3), '(same direction)')"""),
        wrap("## 2. Optimization: gradient descent\nModel: prediction = w × x. One example: x = 2, true y = 8. Start at w = 1, learning rate 0.1."),
        ('code', """x, y, w, lr = 2.0, 8.0, 1.0, 0.1
for step in range(4):
    pred = w * x
    loss = (pred - y) ** 2
    grad = 2 * (pred - y) * x
    print(f"step {step}: w={w:.3f}  prediction={pred:.3f}  loss={loss:.3f}  gradient={grad:.3f}")
    w = w - lr * grad"""),
        ('code', """# The same idea on 200 noisy points, fitting a slope and an intercept
rng = np.random.default_rng(0)
X = rng.uniform(0, 10, 200); Y = 3 * X + 4 + rng.normal(0, 2, 200)
w, b, lr = 0.0, 0.0, 0.01
for i in range(2000):
    err = (w * X + b) - Y
    w -= lr * 2 * (err * X).mean(); b -= lr * 2 * err.mean()
print(f"learned slope {w:.2f} and intercept {b:.2f}  (true values 3 and 4)")"""),
        wrap("## 3. Probability: Bayes' rule and the base-rate trap\nA disease affects 1 in 1,000 people. The test is 99% accurate both ways. You test positive. How likely is it that you are sick?"),
        ('code', """population = 100_000
sick = population // 1000
healthy = population - sick
true_pos = 0.99 * sick
false_pos = 0.01 * healthy
print(f"true positives {true_pos:.0f}, false positives {false_pos:.0f}")
print(f"P(sick | positive) = {true_pos / (true_pos + false_pos):.1%}")"""),
        wrap("## 4. Statistics: is model B really better?\nModel A gets 900 of 1,000 test cases right, model B gets 912. We shuffle which model got which answer 10,000 times to see how often luck alone gives a gap this big. (This simple shuffle assumes the two models' mistakes are unrelated; for two models scored on the same cases, chapter 1.8's *Go deeper* section names the paired test to use in practice.)"),
        ('code', """rng = np.random.default_rng(1)
a = np.r_[np.ones(900), np.zeros(100)]
b = np.r_[np.ones(912), np.zeros(88)]
observed = b.mean() - a.mean()
pool = np.r_[a, b]
gaps = []
for _ in range(10_000):
    rng.shuffle(pool)
    gaps.append(pool[1000:].mean() - pool[:1000].mean())
p = np.mean(np.array(gaps) >= observed)
print(f"observed gap {observed:.1%};  share of shuffles at least this big: {p:.1%}")"""),
        wrap("""## What to notice
- A linear model's prediction is just weights times features, added up.
- Each gradient step moves w towards the answer (4), and the loss shrinks quickly.
- With a rare disease, most positive tests are false alarms even with a 99% accurate test.
- A 1.2-point gain on 1,000 cases is easily produced by luck: treat small leaderboard wins with caution.

## Your turn
1. Set the learning rate to 0.3 in part 2. What happens to w? Why?
2. Change the disease rate to 1 in 10. How does P(sick | positive) change?"""),
    ])

# ---------------------------------------------------------------- 1.9
if '1.9' in which:
    build(OUT + '1-9-fairness-check.ipynb', [
        intro('1.9', '1-9-ethics-responsible-ai', 'Run a fairness check on a lending model',
              ["Recompute the chapter's 100-applicant example",
               'Train a loan model on synthetic history that contains a past bias',
               'Measure approval rates and missed good borrowers per group with Fairlearn',
               'See how a cleaner feature set changes the picture'], 15),
        ('code', "!pip -q install fairlearn"),
        wrap("## 1. The chapter's example"),
        ('code', """groups = {'A': dict(applicants=60, approved=36, qualified=40, qualified_approved=34),
          'B': dict(applicants=40, approved=16, qualified=25, qualified_approved=15)}
for g, d in groups.items():
    print(f"group {g}: approval rate {d['approved'] / d['applicants']:.0%}, "
          f"qualified applicants approved {d['qualified_approved'] / d['qualified']:.0%}")
ratio = (16 / 40) / (36 / 60)
print(f"approval-rate ratio B/A = {ratio:.2f}  (below 0.80 fails the four-fifths rule of thumb)")"""),
        wrap("## 2. A model trained on biased history\nTrue ability to repay depends only on income and debt. But past decisions in group B were made more harshly, and a `zip_risk` feature quietly tracks group membership."),
        ('code', """import numpy as np, pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
rng = np.random.default_rng(42)
n = 8000
group = np.where(rng.random(n) < 0.4, 'B', 'A')
income = rng.normal(55, 15, n)
debt = rng.normal(20, 8, n)
zip_risk = (group == 'B') * 1.0 + rng.normal(0, 0.4, n)          # a proxy for group
repays = (0.08 * income - 0.12 * debt + rng.normal(0, 1, n)) > 1.4  # the truth: no group effect
past_approved = repays & ~((group == 'B') & (rng.random(n) < 0.3))  # history: 30% of good B applicants refused
X = pd.DataFrame({'income': income, 'debt': debt, 'zip_risk': zip_risk})
X_tr, X_te, y_tr, y_te, g_tr, g_te, r_tr, r_te = train_test_split(X, past_approved, group, repays, test_size=0.4, random_state=0)
model = LogisticRegression().fit(X_tr, y_tr)
pred = model.predict(X_te)"""),
        ('code', """from fairlearn.metrics import MetricFrame, selection_rate, false_negative_rate
mf = MetricFrame(metrics={'approval rate': selection_rate, 'good borrowers refused': false_negative_rate},
                 y_true=r_te, y_pred=pred, sensitive_features=g_te)
print(mf.by_group.round(3))
print(f"approval-rate ratio B/A: {mf.by_group['approval rate']['B'] / mf.by_group['approval rate']['A']:.2f}")"""),
        wrap("## 3. Remove the proxy and train on true outcomes\nIn real life you rarely have the true outcomes for refused applicants. Here we can cheat, to see what an unbiased model would look like."),
        ('code', """fair = LogisticRegression().fit(X_tr[['income', 'debt']], r_tr)
pred2 = fair.predict(X_te[['income', 'debt']])
mf2 = MetricFrame(metrics={'approval rate': selection_rate, 'good borrowers refused': false_negative_rate},
                  y_true=r_te, y_pred=pred2, sensitive_features=g_te)
print(mf2.by_group.round(3))"""),
        wrap("""## What to notice
- The model never saw the group column, yet it learned the old bias through `zip_risk` and the biased labels.
- Group B's good borrowers are refused far more often: that is the harm, and it is invisible in overall accuracy.
- Dropping the proxy is not enough on its own; the biased labels matter too. Real fixes need both data work and monitoring.

## Your turn
1. Keep the biased labels (`y_tr`) but drop `zip_risk`. How much of the gap remains?
2. Why can't a lender simply "train on true outcomes" like step 3 does?"""),
    ])
