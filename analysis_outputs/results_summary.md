# Does Clothing Shape Body-Part Words?

Abish Kulkarni and Daniel Park

## Results by pair

### HAND / ARM

- Primary model (n=376, 66 family clusters): OR 0.542 [0.324, 0.906], p 0.020. The estimate indicates lower odds as temperature increases. Its 95% CI excludes 1. The direction agrees with the colder-climate prediction. BH-adjusted p 0.049 leaves the decision unchanged at the 0.05 threshold.
- Region-adjusted model (n=376, 66 family clusters): OR 0.476 [0.216, 1.049], p 0.066. The estimate indicates lower odds as temperature increases. Its 95% CI includes 1. The direction agrees with the colder-climate prediction. BH-adjusted p 0.164 leaves the decision unchanged at the 0.05 threshold. Diagnostic cautions: at least one region has no outcome variation, large coefficients or SEs suggest possible separation.
- On the common sample, region adjustment changed the OR from 0.542 to 0.476. The direction was unchanged. The 95% interval width on the log-odds scale changed from 1.028 to 1.579.

### FINGER / TOE

- Primary model (n=356, 91 family clusters): OR 0.452 [0.335, 0.609], p <0.001. The estimate indicates lower odds as temperature increases. Its 95% CI excludes 1. The direction agrees with the colder-climate prediction. BH-adjusted p <0.001 leaves the decision unchanged at the 0.05 threshold.
- Region-adjusted model (n=356, 91 family clusters): OR 0.350 [0.221, 0.554], p <0.001. The estimate indicates lower odds as temperature increases. Its 95% CI excludes 1. The direction agrees with the colder-climate prediction. BH-adjusted p <0.001 leaves the decision unchanged at the 0.05 threshold. Diagnostic cautions: at least one region has no outcome variation, large coefficients or SEs suggest possible separation, numerical warnings during fitting.
- On the common sample, region adjustment changed the OR from 0.452 to 0.350. The direction was unchanged. The 95% interval width on the log-odds scale changed from 0.598 to 0.916.

### FOOT / LEG

- Primary model (n=638, 79 family clusters): OR 0.835 [0.472, 1.475], p 0.534. The estimate indicates lower odds as temperature increases. Its 95% CI includes 1. The point estimate is 0.165 from the comparison value of 1. BH-adjusted p 0.667 leaves the decision unchanged at the 0.05 threshold.
- Region-adjusted model (n=638, 79 family clusters): OR 0.757 [0.451, 1.270], p 0.291. The estimate indicates lower odds as temperature increases. Its 95% CI includes 1. The point estimate is 0.243 from the comparison value of 1. BH-adjusted p 0.394 leaves the decision unchanged at the 0.05 threshold.
- On the common sample, region adjustment changed the OR from 0.835 to 0.757. The direction was unchanged. The 95% interval width on the log-odds scale changed from 1.139 to 1.035.

### MOUTH / LIP

- Primary model (n=338, 94 family clusters) has no reportable estimate. Working correlation outside the admissible range.
- Region-adjusted model (n=338, 94 family clusters): OR 0.807 [0.253, 2.577], p 0.717. The estimate indicates lower odds as temperature increases. Its 95% CI includes 1. The point estimate is 0.193 from the comparison value of 1. BH-adjusted p 0.717 leaves the decision unchanged at the 0.05 threshold. Diagnostic cautions: at least one region has no outcome variation, large coefficients or SEs suggest possible separation.
- The same-sample comparison is unavailable because at least one fit has no reportable estimate.

### NECK / THROAT

- Primary model (n=456, 111 family clusters): OR 1.225 [0.839, 1.791], p 0.294. The estimate indicates higher odds as temperature increases. Its 95% CI includes 1. The point estimate is 0.225 from the comparison value of 1. BH-adjusted p 0.489 leaves the decision unchanged at the 0.05 threshold.
- Region-adjusted model (n=456, 111 family clusters): OR 1.348 [0.753, 2.414], p 0.315. The estimate indicates higher odds as temperature increases. Its 95% CI includes 1. The point estimate is 0.348 from the comparison value of 1. BH-adjusted p 0.394 leaves the decision unchanged at the 0.05 threshold.
- On the common sample, region adjustment changed the OR from 1.225 to 1.348. The direction was unchanged. The 95% interval width on the log-odds scale changed from 0.759 to 1.165.

## Interpretation

In the primary models, hypothesis-pair ORs were below 1 for HAND / ARM, FINGER / TOE. Their 95% CIs were entirely below 1 for HAND / ARM, FINGER / TOE. Among comparison pairs, CIs excluded 1 for none. Estimates were unavailable for MOUTH / LIP.

In the region-adjusted models, hypothesis-pair ORs were below 1 for HAND / ARM, FINGER / TOE. Their 95% CIs were entirely below 1 for FINGER / TOE. Among comparison pairs, CIs excluded 1 for none. Diagnostic cautions apply to HAND / ARM, FINGER / TOE, MOUTH / LIP.

The proposal gives no numerical margin for approximate equality in the comparison pairs.

The proposal’s decision rule also requires Daniel Park’s family-level evidence. This notebook reports the variety-level GEE component.

## Data blitz slide description

The forest plot shows the change in colexification odds per 10°C increase. Primary 95% CIs were below 1 for HAND / ARM, FINGER / TOE, with estimates unavailable for MOUTH / LIP. Region-adjusted 95% CIs were below 1 for FINGER / TOE.

## Draft Methods

We used CLICS4 v1.0 word forms for ten body-part concepts. We applied Unicode NFC, trimmed outer spaces, and folded case while retaining diacritics, phonetic symbols, punctuation and internal spaces. We removed missing and duplicate forms within each variety and concept. A variety was eligible for a pair when both concepts had a recorded form. We coded the pair as colexified when the sets of normalized forms overlapped. We linked CLICS4 metadata by variety ID and merged D-PLACE ecoClimate annual mean temperature (1900–1949) by Glottocode using Daniel Park’s prepared society averages. We divided Celsius values by 10 and fitted one complete-case binomial logit GEE per pair with Glottolog family clusters, exchangeable working correlation and robust sandwich standard errors. Isolates kept their own Glottocode-based clusters. The adjusted models included CLICS4 macroarea effects. We report 95% Wald intervals and two-sided p-values, with supplementary Benjamini–Hochberg adjustment within each set of five planned temperature tests.

## Limitations

Ambient temperature is an indirect measure of clothing and does not capture what people wore or when particular body parts were covered. Family clustering accounts for within-cluster dependence, while genealogical confounding and geographic dependence can remain. Repeated varieties with the same Glottocode share a temperature match, and some model samples are concentrated in a few families. Those features and the family-level evidence are part of Daniel Park’s planned checks. Missing lexical entries and nonrandom climate coverage can affect which varieties enter a model. These observational estimates describe associations and cannot establish a causal clothing effect.
