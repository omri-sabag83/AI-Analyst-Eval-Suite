# Age-group classifier v1: evaluation and deployment recommendation

## Bottom line

**Do not deploy this version to production.** On the 1,000-profile sample the model gets **62% of profiles right** (95% bootstrap CI 59–65%). That is only 16 points better than always guessing "Gen_z" (45.8%), and it is **worse than a one-line rule based on hashtags (75%)**. The model also distorts the age mix that clients would receive: it reports 2.4× too many Baby Boomers and 1.6× too many Gen X, and 31% too few Gen Z. Its confidence scores are inflated, so they can't be used as they stand to filter out unreliable predictions. The inputs do carry enough signal for a much better model, so the team should keep going, not give up.

## What was evaluated

- `model_evaluation_sample.xlsx`: 1,000 profiles, each with true class, predicted class, confidence and the input features. There are no missing values and no duplicate IDs or names.
- True class mix: Gen Z 458, Millennials 401, Gen X 103, Baby Boomers 38.
- **Assumptions:** (1) the sample is held out from the training data and represents production traffic; (2) the `Actual Class` labels are correct. Neither can be checked from the file. If (1) is false, real performance is probably *worse* than reported here.

## Findings

### 1. Overall accuracy is low, and so is agreement once chance is accounted for

| Metric | Value |
|---|---|
| Accuracy | 62.0% (CI 59.1–65.1%) |
| Balanced accuracy (average recall per class) | 64.9% |
| Macro F1 | 0.55 (CI 0.51–0.59) |
| Cohen's kappa | 0.43 (only moderate agreement) |
| Baseline: always predict Gen Z | 45.8% |
| Baseline: predict from the hashtag cluster alone | **75.4%** |

Confusion matrix (rows are the true class, columns the predicted class):

| Actual \ Predicted | Gen_z | Millennials | Gen_x | Baby Boomers | Total |
|---|---|---|---|---|---|
| Gen_z | **276** | 131 | 34 | 17 | 458 |
| Millennials | 38 | **265** | 85 | 13 | 401 |
| Gen_x | 4 | 25 | **45** | 29 | 103 |
| Baby Boomers | 0 | 2 | 2 | **34** | 38 |

| Class | Precision | Recall | F1 |
|---|---|---|---|
| Gen_z | 0.87 | 0.60 | 0.71 |
| Millennials | 0.63 | 0.66 | 0.64 |
| Gen_x | **0.27** | 0.44 | 0.34 |
| Baby Boomers | **0.37** | 0.89 | 0.52 |

The model consistently predicts users as **older than they are**. Of the 380 errors, 309 (81%) put the user in an older group. Two problems stand out:
- 40% of Gen Z are missed. Most of them (131) are labelled Millennials.
- Only 27% of the profiles the model calls "Gen X" are Gen X, and only 37% of its "Baby Boomers" are Baby Boomers. These segments would be mostly the wrong people.

### 2. The segment sizes clients would see are wrong

| Segment | True share | Predicted share | Distortion |
|---|---|---|---|
| Gen_z | 45.8% | 31.8% | −31% |
| Millennials | 40.1% | 42.3% | +5% |
| Gen_x | 10.3% | 16.6% | +61% |
| Baby Boomers | 3.8% | 9.3% | +145% |

Clients buy *segmented* insight, so this matters more than per-profile accuracy. Anything reported "for Baby Boomers" would come mostly (63%) from younger users.

### 3. Much of the accuracy comes from users who state their age

157 bios contain an explicit "Age: NN." On those profiles the model scores **100%**. On the other **843 profiles**, which is the case the model actually needs to handle, accuracy falls to **54.9%** (balanced 57.9%, macro F1 0.48). Gen X precision there is just 0.18. So the headline 62% overstates how well the model infers age from behaviour.

### 4. In practice the model is a crude hashtag lookup, and a poor one

Every profile carries one of four hashtag sets. On profiles with no stated age, the model's prediction matches the "obvious" generation of the hashtag set 81% of the time:

| Hashtag set | Model mostly predicts | Most common true class | Model accuracy |
|---|---|---|---|
| #trending #viral #yolo (423) | Gen_z | Gen_z (89%) | 65% |
| #foodie #travel #workhard (299) | Millennials | Millennials (78%) | 79% |
| #career #familylife #retirement (180) | **Gen_x** (78% of predictions) | **Millennials** (62%), Gen_x only 23% | 38% |
| #classics #grandparents #history (98) | **Baby Boomers** (87%) | Baby Boomers only 33% | 41% |

The model goes by what the "career/retirement" and "classics/grandparents" hashtags *sound like*, not by who actually uses them. That is where most of the over-prediction of Gen X and Baby Boomers comes from. It also gives the other inputs too little weight. Post/likes rate and average word count both rise clearly with age (median word count: Gen Z 8, Millennials 9, Gen X 12, Baby Boomers 14), and bio keywords are informative too ("Student" is never Gen X or older; "Grandparent" is always Baby Boomers).

### 5. Confidence scores are overconfident

Average confidence is 0.75 but accuracy is 0.62 (expected calibration error 0.13). At every confidence level, accuracy is 8–17 points below the stated confidence. For example, predictions at 0.9–1.0 confidence are right only 80% of the time.

| Confidence ≥ | Share of profiles kept | Accuracy |
|---|---|---|
| 0.6 | 81% | 67% |
| 0.7 | 60% | 71% |
| 0.8 | 41% | 75% |
| 0.9 | 20% | 78% |

Confidence does rank predictions in a useful order: correct predictions have a median confidence of 0.79, wrong ones 0.68. But filtering does not rescue this model. Even keeping only the top 20%, it is barely better than the hashtag rule applied to *every* profile.

### 6. Gender (not a model input)

Accuracy is 60% for women and 65% for men (χ² p = 0.17, not significant). Within each true class the gap is small, except Gen Z (58% women vs 66% men). This is worth tracking in the next version but is not a finding by itself.

## How much better a model could be (estimate)

As a quick check of how much signal the inputs hold, I fitted simple models on the same features using 5-fold cross-validation: hashtag set, bio keyword, explicit age, post/likes rate and word count. They reached **78–81% accuracy** (balanced 61–66%), compared with the current 62%. This is an indicative ceiling from a small sample, not a validated model. It still shows that the inputs support a clearly better classifier. The minority classes (Gen X and Baby Boomers, 141 profiles together) remain the hard part.

## Recommendations

1. **Do not ship v1.** It is beaten by a trivial hashtag rule, and it systematically inflates the older segments that clients would pay for.
2. **Retrain to learn from the data, not from the hashtags' names.** Use the hashtag set as one feature among several, learning which age groups actually use each set. Give real weight to word count, post/likes rate and bio keywords. Pull out "Age: NN" directly when it is present: that is a deterministic rule, not something to learn.
3. **Handle the class imbalance.** Gen X and Baby Boomers make up only 14% of the sample. Collect more labelled examples of them, use class weights, and report per-class precision and recall, not just accuracy.
4. **Calibrate the confidence scores** (e.g. with Platt or isotonic scaling on held-out data), then pick a confidence threshold below which a profile is reported as "unclassified".
5. **Correct the segment shares in aggregate reporting.** Use the confusion matrix to adjust predicted shares back towards the true mix before quoting them to clients.
6. **Set acceptance criteria before the next review**, for example: beats the hashtag baseline by a clear margin, precision of at least 0.6 for every segment, predicted segment shares within ±20% of the true shares, calibration error below 0.05. Also evaluate on a larger, confirmed held-out sample drawn from production-like traffic, reported separately for profiles with and without a stated age.
