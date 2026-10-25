# Age-group classifier v1: evaluation and deployment recommendation

## Recommendation: do not deploy yet

The model gets **62% of profiles right**, with a 95% CI of 59–65% from 2,000 bootstrap resamples. Its errors are not random. **81% of them push users into an older age group than they really are.** Clients will see age segments built from these predictions, so the segment sizes would be wrong:

| Age group | True share of sample | Share the model reports | Distortion |
|---|---|---|---|
| Gen Z | 45.8% | 31.8% | about 1 in 3 Gen Z users goes missing |
| Millennials | 40.1% | 42.3% | roughly right in size, but only 63% of the users in it are Millennials |
| Gen X | 10.3% | 16.6% | 1.6× too big, and 73% of the users in it are not Gen X |
| Baby Boomers | 3.8% | 9.3% | 2.4× too big, and 63% of the users in it are not Boomers |

The two smallest segments would mostly contain the wrong people, and anything a client reports about "what Gen X / Boomers share" would mostly describe younger users. The good news is that the problem looks fixable: the errors come from a few specific, identifiable causes, and the same inputs support far better accuracy (see §4).

## 1. Data and assumptions
- The sample has 1,000 profiles, one row each, with unique IDs, no missing values and no duplicate rows. The true classes are imbalanced: Gen Z 458, Millennials 401, Gen X 103, Boomers 38.
- **Assumption:** `Actual Class` is reliable ground truth, and the sample is representative of production traffic. How it was drawn isn't documented, so both should be confirmed.
- **Gender** is in the file but isn't listed as a model input. It also doesn't seem to match the names (for example, "Rita Clark" is labelled Male). I treated it as unreliable and didn't use it to draw conclusions.
- About 16% of bios state the age outright ("Age: 24"). At least one stated age is under 18, which matters for privacy and compliance if minors are in scope.

## 2. Overall performance

| Class | Precision | Recall | F1 | n (true) |
|---|---|---|---|---|
| Gen Z | 0.87 | 0.60 | 0.71 | 458 |
| Millennials | 0.63 | 0.66 | 0.64 | 401 |
| Gen X | 0.27 | 0.44 | 0.34 | 103 |
| Baby Boomers | 0.37 | 0.89 | 0.52 | 38 |
| **Accuracy 0.62, macro-F1 0.55** (95% CI 0.51–0.59) | | | | |

Confusion matrix (rows are the true class, columns the predicted class):

| | Gen Z | Millennials | Gen X | Boomers |
|---|---|---|---|---|
| **Gen Z** | 276 | 131 | 34 | 17 |
| **Millennials** | 38 | 265 | 85 | 13 |
| **Gen X** | 4 | 25 | 45 | 29 |
| **Boomers** | 0 | 2 | 2 | 34 |

Of the 380 errors, 309 predict an older group than the true one and 71 a younger one.

**The headline number is flattered by easy cases.** On the 157 profiles whose bio states an age, the model is 100% correct. On the other 843, which are the cases a model is actually needed for, it is **55% correct** (macro-F1 0.48). Gen X precision on those cases is 0.18.

## 3. Why it fails: the main error patterns
1. **It relies on hashtags and maps one hashtag set to the wrong group.** Profiles use one of four hashtag sets, and the model's prediction largely follows the set. The `#career/#familylife/#retirement` set (180 profiles) is mostly **Millennials** (111) in reality, but the model labels 78% of these profiles **Gen X**. That set alone accounts for 83 Millennials-predicted-as-Gen-X errors, and the model gets only 38% of the set right. The `#history/#classics/#grandparents` set (98 profiles) is spread across all four groups, yet the model labels 87% of it Boomers, which explains the inflated Boomer segment.
2. **It underuses clear bio signals:**
   - "Student" profiles are never Gen X or Boomers in this sample, but the model puts 40 of 290 students there. It also labels 107 students Millennials, although only 79 are.
   - "Parent" and "Senior Director" profiles are never Gen Z or Boomers, but the model gives them those labels in 28 cases.
   - The model gets only 41–44% of Parent and Senior Director profiles right.
3. **Its confidence scores are overstated.** Higher confidence does go with higher accuracy, so the score ranks cases sensibly, but it overstates accuracy everywhere:

| Confidence | n | Stated (mean) | Actual accuracy |
|---|---|---|---|
| 0.50–0.60 | 212 | 0.55 | 0.40 |
| 0.60–0.70 | 206 | 0.66 | 0.58 |
| 0.70–0.80 | 189 | 0.76 | 0.65 |
| 0.80–0.90 | 224 | 0.86 | 0.71 |
| 0.90–1.00 | 169 | 0.95 | 0.80 |

   Keeping only predictions with confidence ≥ 0.8 raises accuracy to just 75%, and only 41% of profiles qualify. So filtering on confidence doesn't rescue the model.

## 4. How much better it could be (estimate)
As a check on how much the inputs can support, I fitted simple models on this same sample, using 5-fold cross-validation:
- A one-line rule that assigns each hashtag set its most common true class: **75% accuracy**.
- A shallow decision tree or logistic regression using hashtag set, bio role and keywords, stated age, posts-to-likes ratio and word count: **80–81% accuracy**, macro-F1 about 0.66.

**These are estimates, not replacement models.** They are fitted and tested within a single sample of 1,000. The sample looks very regular (fixed bio templates and hashtag sets), so real Instagram data will be harder. Still, the inputs carry far more information than v1 uses, and v1 does worse than even the trivial hashtag rule.

## 5. Next steps
1. **Retrain with the fixes above:**
   - Correct how the hashtag sets are mapped, or learn it from labelled data rather than assuming it.
   - Add bio role keywords (Student, Parent, Senior Director, Retired, Grandparent, Professor) and explicitly parse stated ages.
   - Use the posts-to-likes ratio and word count, which differ clearly by group: median word count is 8 for Gen Z and 14 for Boomers.
   - Handle class imbalance properly, rather than over-predicting the small classes.
2. **Calibrate the confidence scores** (for example with isotonic or Platt scaling), then offer an "unknown" bucket for low-confidence cases instead of forcing a label.
3. **Correct segment sizes for clients.** Even with a better model, estimate group shares with a correction based on the confusion matrix, and report them with uncertainty ranges, not as raw counts of predictions.
4. **Set acceptance criteria before the next review.** Suggested bars:
   - Macro-F1 ≥ 0.75 on profiles *without* a stated age.
   - Precision ≥ 0.6 for every class.
   - Every segment's predicted share within ±2 points of its true share.
   - All of the above measured on a fresh, held-out, representative sample with a documented sampling method.
5. **Governance:**
   - Confirm how the ground truth was obtained.
   - Decide how profiles that appear to belong to minors are handled.
   - Remove or fix the unreliable `Gender` field before anyone uses it for segmentation.
