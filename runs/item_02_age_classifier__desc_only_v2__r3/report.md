# Age-group classifier v1: evaluation and deployment recommendation

## Bottom line

**Don't deploy v1 to production yet.** On the 1,000-profile sample the model gets **62% accuracy** (95% CI 59–65%). Macro-F1 is **0.55** and Cohen's kappa is **0.43**. Four things stand behind the recommendation:

1. **Most of its accuracy comes from profiles that state their age.** When the bio says "Age: NN" (157 profiles), the model is right **100%** of the time. On the other 843 profiles, which are the cases a model is actually needed for, accuracy is **55%**. That is only about 9 points better than always guessing "Gen_z" (46%).
2. **It skews older, which distorts the segment shares clients would see.** The model calls 9.3% of profiles Baby Boomers, but only 3.8% are (2.4×). It calls 16.6% Gen X against a true 10.3%, and only 31.8% Gen Z against a true 45.8%. Of its 380 errors, **309 (81%) put the person in an older generation than they really are**.
3. **The older-segment labels are unreliable.** When the model says "Gen X" it is right **27%** of the time; when it says "Baby Boomer", **37%**. Half of its "Gen X" predictions are actually Millennials.
4. **Its confidence score is inflated.** Average stated confidence is 75%, but it is right only 62% of the time (expected calibration error 0.13). The score does rank predictions usefully, though: higher confidence does mean more likely correct.

A simple lookup, "assign the age group most common for this profile's hashtag set", scores **75%** on the same sample, well above the model's 62%. This is measured in-sample (see caveats), but it strongly suggests the model is making poor use of a signal it already has.

---

## Data and assumptions

- One sheet, 1,000 rows, no missing values, no duplicate IDs. Columns: actual class, predicted class, confidence, and the input features (name, bio, gender, hashtags, posts/likes rate, average word count).
- True class mix: Gen Z 458, Millennials 401, Gen X 103, Baby Boomers 38. This is heavily imbalanced, so I report per-class and macro metrics alongside accuracy.
- **Assumption:** `Actual Class` is correct ground truth, and the sample reflects the profiles the model will see in production. I don't know whether this sample was part of the model's training data. If it was, the real-world numbers would be *worse* than those below.
- **Assumption:** the four classes are ordered by age (Gen Z < Millennials < Gen X < Boomers). I use this ordering to describe error direction.
- The data looks partly synthetic or templated: there are only 4 hashtag sets, about a dozen bio templates, and generic names. Conclusions about how the model behaves *on this sample* are solid. How well they carry over to real Instagram profiles is a separate question (see next steps).

## Evidence

### 1. Overall and per-class performance

Confusion matrix (rows = actual, columns = predicted):

| Actual \ Predicted | Gen_z | Millennials | Gen_x | Baby Boomers | Total |
|---|---|---|---|---|---|
| **Gen_z** | **276** | 131 | 34 | 17 | 458 |
| **Millennials** | 38 | **265** | 85 | 13 | 401 |
| **Gen_x** | 4 | 25 | **45** | 29 | 103 |
| **Baby Boomers** | 0 | 2 | 2 | **34** | 38 |
| **Total predicted** | 318 | 423 | 166 | 93 | 1,000 |

| Class | Precision | Recall | F1 | Support |
|---|---|---|---|---|
| Gen_z | 0.87 | 0.60 | 0.71 | 458 |
| Millennials | 0.63 | 0.66 | 0.64 | 401 |
| Gen_x | **0.27** | 0.44 | **0.34** | 103 |
| Baby Boomers | **0.37** | 0.89 | 0.52 | 38 |
| Macro avg | 0.53 | 0.65 | 0.55 | |

- Accuracy is 62.0% (bootstrap 95% CI 59.1–65.1%). Macro-F1 is 0.55 (CI 0.51–0.59).
- Baseline: always predicting the largest class gives 45.8%.
- Gen Z predictions are trustworthy (87% precision), but 40% of real Gen Z users get labelled as someone older.
- Boomer recall looks good (89%), but only because the model labels far too many people Boomers. 59 of its 93 Boomer calls are wrong.

### 2. Error direction: the model ages people up

Steps between actual and predicted generation (− means predicted older):

| Error | −3 | −2 | −1 | 0 (correct) | +1 | +2 |
|---|---|---|---|---|---|---|
| Profiles | 17 | 47 | 245 | 620 | 65 | 6 |

309 errors predict an older generation and 71 predict a younger one. Most errors are one step off, but 70 skip two or three generations, e.g. 17 Gen Z users labelled Baby Boomers.

**Impact on client deliverables:** segment shares, the product clients actually buy, would be biased.

| Segment | True share | Model's share | Bias |
|---|---|---|---|
| Gen_z | 45.8% | 31.8% | −14.0 pts |
| Millennials | 40.1% | 42.3% | +2.2 pts |
| Gen_x | 10.3% | 16.6% | +6.3 pts |
| Baby Boomers | 3.8% | 9.3% | +5.5 pts (2.4×) |

Any insight reported for the "Gen X" or "Boomer" segment would be mostly about other people: 73% and 63% of those segments would be misassigned.

### 3. Where the accuracy comes from: explicit age in the bio

| Profiles | n | Accuracy |
|---|---|---|
| Bio states "Age: NN" | 157 | **100%** |
| No stated age | 843 | **55%** |

On the no-stated-age group, macro-F1 is 0.48, Gen X precision is 0.18, and Boomer precision is 0.31. This "real" inference task is where the model's value would have to come from, and it performs weakly there. Profiles with a stated age could be handled by a simple text rule without a model at all.

### 4. The model under-uses the hashtag signal

There are only four hashtag sets in the data, and each lines up strongly with one generation:

| Hashtag set | Most common true class | Share of its profiles | What the model mostly predicts |
|---|---|---|---|
| #trending #viral #yolo | Gen_z | 377/423 (89%) | Gen_z 296, **Millennials 110** |
| #foodie #travel #workhard | Millennials | 234/299 (78%) | Millennials 275 |
| #career #familylife #retirement | Millennials | 111/180 (62%) | **Gen_x 140** |
| #classics #grandparents #history | Baby Boomers | 32/98 (33%) | **Baby Boomers 85** |

The model maps "#career/#familylife/#retirement" to Gen X and "#classics/#grandparents/#history" to Boomers. Those mappings look intuitive, but in this data those sets are mostly Millennials, and a mix of all generations, respectively. This is the main source of the older skew. Assigning each hashtag set its most common class gives 75.4% accuracy, against the model's 62.0%. That is an in-sample rule fit to 4 groups, so it is slightly optimistic, but the 13-point gap is far larger than that optimism could account for.

Posts/likes rate and word count also differ by generation: older groups post longer captions and have higher ratios. But the model's wrong "older" calls go with high values of these features whatever the true class. For example, Gen Z users predicted as Boomers average 13.9 words per post, against 7.8 for correctly predicted Gen Z. So the model may be leaning too hard on these features too.

### 5. Confidence score

| Confidence band | n | Mean confidence | Actual accuracy |
|---|---|---|---|
| 0.50–0.60 | 212 | 0.55 | 0.40 |
| 0.60–0.70 | 206 | 0.66 | 0.58 |
| 0.70–0.80 | 189 | 0.76 | 0.65 |
| 0.80–0.90 | 224 | 0.86 | 0.71 |
| 0.90–1.00 | 169 | 0.95 | 0.80 |

- In every band the model is right less often than its confidence says, by 10–15 points.
- It ranks correctly: higher confidence means higher accuracy. So a threshold can trade coverage for quality. Keeping only predictions with confidence ≥ 0.8 keeps 41% of profiles at 75% accuracy, but Gen X F1 stays poor (0.38). **Thresholding does not fix the older-segment problem.**
- On profiles without a stated age, the top band (≥ 0.9) is right only 76% of the time.

### 6. Other checks

- **Gender:** accuracy is 60% for profiles labelled Female (n=659) and 65% for Male (n=341). The gap comes mainly from Gen Z (58% vs 66%). It is modest and within noise at this sample size, but worth monitoring for fairness.
- **Stability across the sample:** accuracy by User_ID quintile ranges from 56% to 69%. No clear trend, consistent with sampling noise.

## Recommendation

**Not ready for production as a general age segmenter.** Accuracy is 62% overall and 55% when age isn't stated. The bias toward older generations would distort client-facing segment shares, and Gen X / Boomer precision of 27–37% means those segments would be mostly mislabelled.

If there is commercial pressure to ship something, the only defensible limited release is:
- a **Gen Z vs. not-Gen-Z** flag (87% precision for Gen Z predictions), or a rule for profiles that **state their age** (100% here);
- clearly labelled as beta, with **no** Gen X / Boomer segments reported;
- with the confidence score **recalibrated** before it is shown to anyone.

## What should happen next

1. **Fix the class imbalance and the older bias.** Retrain with class weighting or resampling, then tune decision thresholds per class so predicted shares match true shares. Older generations are only 14% of profiles, so more labelled Gen X and Boomer examples are needed.
2. **Re-examine feature use.** The hashtag-set signal is stronger than the model exploits; investigate why "#career/#familylife/#retirement" pushes predictions to Gen X. Add an explicit rule or feature for stated ages ("Age: NN") and occupational cues ("Student", "Retired", "Grandparent").
3. **Beat simple baselines before re-review.** The next version should clearly beat (a) the majority-class baseline (46%) and (b) the hashtag-lookup rule (75%), on a **held-out** set the model never trained on, especially among profiles without a stated age.
4. **Calibrate the confidence score** (e.g. temperature or isotonic scaling on a validation set), so that "0.8" really means about 80%.
5. **Evaluate on segment-share error, not just accuracy.** That is what clients consume. If some misclassification remains, apply confusion-matrix-based prevalence correction when reporting segment sizes.
6. **Validate on real, current data.** This sample looks templated (4 hashtag sets, ~12 bio templates). Before launch, test on a fresh, representative, independently labelled set of real profiles, check the gender gap again, and set up post-launch monitoring of predicted segment shares.
7. **Suggested acceptance criteria for v2** (to agree with stakeholders): macro-F1 ≥ 0.70, precision ≥ 0.60 for every class, predicted share of each segment within ±3 points of the true share, and expected calibration error ≤ 0.05, all measured on held-out data excluding profiles with a stated age.
