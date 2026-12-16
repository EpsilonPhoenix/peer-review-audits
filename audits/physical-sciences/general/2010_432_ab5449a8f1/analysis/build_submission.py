import json, pathlib
root = pathlib.Path('/tmp/apr-swarm-work/paper_37ef913e8a9c/data/papers/432_ab5449a8f1')
s1 = (root/'analysis/test_script1.py').read_text()
s2 = (root/'analysis/test_script2.py').read_text()
s3 = (root/'analysis/test_script3.py').read_text()

def anchor(quote, location, kind='text'):
    return {'exact_quote': quote, 'location': location, 'source_kind': kind}

tickets = []

tickets.append({
  'violation_type': 'math_derivation_error',
  'severity': 'high',
  'title': 'Zero-mean normalization breaks the claimed exact intensity invariance of the LFW cosine model',
  'headline': 'Subtracting average brightness breaks the claimed brightness invariance',
  'impact_tier': 'major',
  'claim_ids': ['C5'],
  'direction': 'weakens',
  'anchors': [
    anchor('makes the entire model analytically invariant to rescaling of the pixels by a positive scalar.', 'Section 6.1 (Network architecture)'),
    anchor('In order to make the feature extractor exactly equivariant, we do not use biases into the hidden units.', 'Section 6.1 (Network architecture)'),
    anchor('The same image normalization procedure used for Jittered-Cluttered NORB is applied here as well.', 'Section 6.2 (Training)'),
    anchor('They are normalized to be zero-mean and divided by the average standard deviation of all the pixels in all the training images.', 'Section 5.1 (Training)'),
    anchor('normalise each component of the data to have zero mean and unit variance', 'Section 1.2 (Gaussian units)'),
  ],
  'summary': 'Section 6.1 says that removing biases from the hidden units makes the face-verification model analytically unchanged when pixel values are multiplied by a positive number, because a cosine compares the directions of two feature vectors. But the faces fed to the model are first centered by subtracting their average pixel values. Subtracting a fixed average is not the same as multiplying: when an image is scaled up, the subtracted average is not scaled with it, so the shift behaves like an extra bias. Units can therefore switch on or off in a way the paper proof rules out, and the angle between two face features can change. This undermines the exact-invariance claim, although it does not by itself change the Table 3 accuracy comparison, because both unit types received the same preprocessing.',
  'math_or_logic_trace': 'Let z = (x - mu)/s be the normalized input, with s > 0 and mu the nonzero per-component mean removed in the normalization described in Sections 1.2, 5.1 and 6.2. For a positive scale alpha, the scaled normalized input is (alpha*x - mu)/s, whereas positive homogeneity would require alpha*z = (alpha*x - alpha*mu)/s. For a zero-bias first layer this gives relu(W*(alpha*x - mu)/s) versus alpha*relu(W*(x - mu)/s) = relu(W*(alpha*x - alpha*mu)/s). The two differ by W*(alpha - 1)*mu/s inside the relu, which is generally nonzero, so the activity pattern and feature direction need not be preserved, and later layers and the cosine need not be invariant. The Section 3 proof assumes unshifted intensities enter zero-bias noise-free units; the implemented zero-mean shift violates that condition. The standalone script gives a concrete zero-bias relu counterexample: with the mean shift subtracted the cosine changes from 0.0000 to 0.2959 when both images are doubled, while without the shift it stays at 0.4830.',
  'verification_script': s1,
  'verification_stdout': 'subtract_mean=False: cosine=0.4830 scaled_cosine=0.4830 change=0.0000\nsubtract_mean=True: cosine=0.0000 scaled_cosine=0.2959 change=0.2959',
  'related_flag_ids': []
})

tickets.append({
  'violation_type': 'non_significant_spin',
  'severity': 'high',
  'title': 'Abstract and summary overstate the uncertain LFW advantage',
  'headline': 'The face-test win is called settled, but the results section says it is too uncertain to be sure of',
  'impact_tier': 'major',
  'claim_ids': ['C4'],
  'direction': 'weakens',
  'anchors': [
    anchor('better for object recognition on the NORB dataset and face verification on the Labeled Faces in the Wild dataset.', 'Abstract'),
    anchor('and showed that they work better than binary hidden units for recognizing objects and comparing faces.', 'Section 8 (Summary)'),
    anchor('Models using NReLUs seem to be more accurate, but the standard deviations are too large to draw firm conclusions.', 'Section 6.3 (Classification Results)'),
    anchor('No | 0.7925 \u00b1 0.0173 | 0.7768 \u00b1 0.0070', 'Table 3, no pre-training row', 'table'),
    anchor('Yes | 0.8073 \u00b1 0.0134 | 0.7777 \u00b1 0.0109', 'Table 3, pre-training row', 'table'),
  ],
  'summary': 'The Table 3 averages favor the new units, especially with pre-training, but Section 6.3 itself warns that the spreads are too large for firm conclusions and that part is dropped in the abstract and summary. Without pre-training the gap is only 0.0157 and a simple interval for the difference includes zero. The two model types were tested on the same splits, so the proper comparison would pair the results split by split; the paper reports only the overall averages and spreads, from which that paired comparison cannot be recovered. The pre-trained gap is larger and points the same way, so the direction is suggestive rather than disproved. The problem is presenting the face-verification advantage as established when the results section says it is not firmly established.',
  'math_or_logic_trace': 'From Table 3 (5 merged folds): no pre-training diff = 0.7925 - 0.7768 = 0.0157, illustrative Welch t = 1.881, df = 5.28, p = 0.1157, 95% CI (-0.0054, 0.0368) includes zero. With pre-training diff = 0.8073 - 0.7777 = 0.0296, Welch t = 3.832, df = 7.68, p = 0.0054, 95% CI (0.0117, 0.0475). The Welch calculation treats the two conditions as independent, but they use the same splits, so a paired fold-difference test is the relevant one. A paired SD depends on the unreported correlation between fold accuracies: SD_diff = sqrt(sd1^2 + sd2^2 - 2*rho*sd1*sd2). Over rho in [-1, 1] the paired t (df = 4) ranges from 1.445 to 3.408 without pre-training (p about 0.222 to 0.027), crossing the usual 0.05 line, so the reported marginal means and SDs alone cannot settle the paired comparison. This matches the authors own Section 6.3 caveat, which the abstract and summary omit.',
  'verification_script': s2,
  'verification_stdout': 'No: diff=0.0157 Welch_t=1.881 df=5.28 p=0.1157 95%_CI=(-0.0054, 0.0368)\nNo: paired_t_range_rho[-1,1]=(1.445, 3.408)\nYes: diff=0.0296 Welch_t=3.832 df=7.68 p=0.0054 95%_CI=(0.0117, 0.0475)\nYes: paired_t_range_rho[-1,1]=(2.724, 26.475)',
  'related_flag_ids': []
})

tickets.append({
  'violation_type': 'sample_size_drift',
  'severity': 'low',
  'title': 'Five merged folds make the Table 3 spreads unlike the official ten-fold spreads',
  'headline': 'The uncertainty comes from five larger test folds, not the official ten, so the spreads are not directly comparable',
  'impact_tier': 'minor',
  'claim_ids': ['C4'],
  'direction': 'weakens',
  'anchors': [
    anchor('must be computed using ten-fold cross validation using the ten pre-specified splits of the dataset.', 'Section 6.3 (Classification Results)'),
    anchor('To speed up experiments, we merge two splits into one and perform five-fold cross validation.', 'Section 6.3 (Classification Results)'),
    anchor('10 splits of the dataset for 10-fold cross validation, each containing 5,400 training pairs and 600 test pairs.', 'Section 6.2 (Training)'),
    anchor('The two current best LFW results are 0.8683 \u00b1 0.0034 (Wolf et al., 2009), and 0.8529\u00b10.0123 (Kumar et al., 2009).', 'Section 6.3 (Classification Results)'),
  ],
  'summary': 'The official LFW rules require ten folds, each with 600 test pairs. The authors openly say they merged pairs of splits into five folds to speed up experiments, so each of their folds has 1200 test pairs. The average accuracy still covers the same test pairs, but a spread computed across five larger folds is a different kind of quantity from a spread across ten smaller official folds: ordinary sampling variation shrinks as a fold gets more test pairs, and a spread estimated from only five folds is itself less stable. The Table 3 plus-or-minus values should therefore not be read as the same kind of uncertainty as the official-protocol results quoted right afterwards. The authors disclose the merged protocol and also note other differences from those best results, and the accuracy gap to them is large, so this is a minor comparability problem rather than a challenge to the internal unit-type comparison.',
  'math_or_logic_trace': 'Official protocol stated in Sections 6.2-6.3: 10 splits, 600 test pairs each. Authors protocol: merge two splits, giving 5 folds of 1200 test pairs each. For a fold accuracy near p = 0.80, the binomial sampling SD is sqrt(p*(1-p)/n): 0.0163 for n = 600 versus 0.0115 for n = 1200, a ratio of 0.707. Hence even the sampling component of a fold spread is expected to be about 29% smaller under the merged design, before any model differences, and it is estimated from 5 rather than 10 fold values. Table 3 spreads and quoted ten-fold benchmark spreads are therefore not like-for-like measures of spread, although the pooled mean accuracy over all test pairs remains comparable in coverage.',
  'verification_script': s3,
  'verification_stdout': 'p=0.80 sd_600=0.0163 sd_1200=0.0115 ratio=0.707\nfolds: official=10 merged=5 test_pairs_per_fold: official=600 merged={2 * 600}'.replace('{2 * 600}', '1200'),
  'related_flag_ids': []
})
# Fix stdout of ticket3 to exact run output (second line already plain)
tickets[2]['verification_stdout'] = 'p=0.80 sd_600=0.0163 sd_1200=0.0115 ratio=0.707\nfolds: official=10 merged=5 test_pairs_per_fold: official=600 merged=1200'

submission = {
  'new_tickets': tickets,
  'clean_audit_summary': None,
  'checks_performed': [
    'Triaged all four deterministic table_math flags: dismissed as false positives because the NORB columns are independent test error rates for alternative model conditions, not shares that must sum to 100%; the flagged tables are outside the LFW scope of this packet.',
    'Recomputed Table 3 differences from the reported means and SDs (no pre-training diff 0.0157; pre-trained diff 0.0296), including illustrative Welch intervals and the range of paired t values allowed by the unreported fold correlation; the no-pre-training interval includes zero.',
    'Checked Table 3 means for GRIM feasibility over 6000 test pairs (integer correct counts 4755, 4661, 4844 and 4666 are consistent with the rounded means) and checked that fold SDs of the reported sizes are attainable with 1200 pairs per fold under either sample or population SD conventions; no impossible-statistic ticket opened.',
    'Checked the cosine-distance invariance argument algebraically against the stated preprocessing and with a standalone zero-bias relu counterexample; found the zero-mean shift breaks positive homogeneity.',
    'Audited the merged five-fold protocol against the official ten-fold, 600-test-pair rules stated in Sections 6.2 and 6.3, and quantified the resulting change in fold size and sampling spread.',
    'Audited background cropping: both unit types use the same central 144x144 to 32x32 images, and the paper discloses that background is mostly rather than fully removed and lists other differences for the cited benchmarks, so no internal-comparison ticket was opened for cropping.',
    'Checked identity handling in Section 6.2: pre-training uses training-split faces, test identities are disjoint from training identities, and the Pubfig development set contains no LFW identities; no leakage ticket opened.',
    'Checked that no replication code or data files are present, so Table 3 and the invariance claim were audited from the reported text, numbers and derivations only.'
  ]
}

out = root/'analysis/pkt_46be324b7cb6_submission.json'
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + '\n')
print('written', out)
