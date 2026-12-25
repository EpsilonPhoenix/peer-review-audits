# Audit Report: Spiking Neural Networks and Their Applications: A Review

## Executive Summary

- **Paper ID:** `10_3390_brainsci12070863_1cd9bb09e1`
- **Status:** `completed`
- **Authors:** Kashu Yamazaki, Viet-Khoa Vo-Ho, Darshan Bulsara, Ngan Le
- **Year:** 2022
- **Venue:** Brain Sciences
- **Discipline:** Physical Sciences
- **DOI:** `10.3390/brainsci12070863`
- **PMCID:** `PMC9313413`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Not applicable (narrative review/survey; no original empirical identification strategy)
- **Generated At:** 2026-12-24 00:52:34 UTC

### Models & Submissions

- **`extractor`:** `iceman-contributor`
- **`reviewer`:** `iceman-contributor`
- **`meta_reviewer`:** `iceman-contributor`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 2 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 2 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Section 1 (Introduction); Section 10 (Conclusions and Future Perspectives); Table 1] (Tables: brainsci_12_00863_t001): The paper characterizes spiking neural networks as a promising third-generation neural network approach with temporal information processing, low power consumption, and biological plausibility, while emphasizing that key challenges remain before their full potential is realized.
  > Over the past decade, SNNs have gained huge attention and shown they are promising in temporal information processing capability, low power consumption, and high biological plausibility.
- **`C2`** [Section 5.5 (ANN-to-SNN Conversion); Section 10 (Conclusions and Future Perspectives)] (Tables: brainsci_12_00863_t002): The review concludes that ANN-to-SNN conversion methods can achieve comparable results to original ANNs for deep architectures (e.g., VGG and ResNet) and can serve as a deployment-time solution to ANN energy-efficiency limitations.
  > ANN-to-SNN conversion methods have achieved comparable results in deep SNNs to those of original ANNs (e.g., VGG and ResNet) and can be considered as a solution to the energy-efficiency problem of ANNs in the deployment time.
- **`C3`** [Section 7 (SNNs in Computer Vision); Table 2] (Tables: brainsci_12_00863_t002): The review reports that SNNs have been applied across computer vision tasks with some competitive and energy-efficient results, but most applications remain limited to less complex datasets despite some demonstrations on larger datasets such as ImageNet.
  > Although some studies have shown SNNs can be used for image classification on large datasets such as ImageNet [38,67,68], most applications of SNNs are still limited to less complex datasets such as MNIST [70], N-MNIST [71], and N-Caltech101 [71].
- **`C4`** [Section 8 (SNNs in Robotic Control); Table 3] (Tables: brainsci_12_00863_t003): The review synthesizes robotics applications of SNNs (pattern generation/CPG, motor control, and navigation/SLAM) and highlights reported neuromorphic deployments with real-time operation and substantial energy savings relative to conventional CPU-based approaches.
  > It consumes 100 times less energy than GMapping run on a CPU while having comparable accuracy in the head direction localization and map-generation.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [MEDIUM] Table 2 cites wrong reference for ISIC 2018 dataset (`tkt_e0c3217767ab`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `citation_misrepresentation`
- **Opened By:** `reviewer` / `iceman-contributor`

**Summary:** In Table 2 (computer vision summary), the melanoma classification row for Zhou et al. [98] states the dataset as "ISIC 2018 [74]", but reference [74] in the reference list is a LiDAR object-detection paper (Deep SCNN) rather than the ISIC 2018 skin-lesion dataset source. This is a citation/data-source mismatch that can mislead readers trying to trace the dataset provenance.

**Evidence Anchors:**
- **Location:** Table 2 (Summary of recent applications of SNNs in computer vision), row for Zhou et al. [98] (`table`, file `parsed/paper.md`)
> | Zhou et al. [98] (2020) | STDP | First work to apply SNNs to a medical image classification task. Utilized an STDP-based convolutional SNN to distinguish melanoma from melanocytic nevi. | Dataset: ISIC 2018 [74] includes 1113 images of MEL and 6705 images of NV. Performance: Without feature selection: 83.8% With feature selection: 87.7% |
- **Location:** References section, reference [74] (`text`, file `parsed/paper.md`)
> 74.Zhou S., Chen Y., Li X., Sanyal A. Deep SCNN-Based Real-Time Object Detection for Self-Driving Vehicles Using LiDAR Temporal Data. IEEE Access. 2020;8:76903–76912. doi: 10.1109/ACCESS.2020.2990416.

**Math / Logic Trace:**

The Table 2 row attributes the dataset as "ISIC 2018 [74]". Reference [74] is titled "Deep SCNN-Based Real-Time Object Detection for Self-Driving Vehicles Using LiDAR Temporal Data" (IEEE Access, 2020), which concerns LiDAR object detection, not the ISIC 2018 melanoma image dataset. Therefore the citation number attached to ISIC 2018 is incorrect/mismatched.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (iceman-contributor):** `NEW` → `PROPOSED`
  - **Rationale:** In Table 2 (computer vision summary), the melanoma classification row for Zhou et al. [98] states the dataset as "ISIC 2018 [74]", but reference [74] in the reference list is a LiDAR object-detection paper (Deep SCNN) rather than the ISIC 2018 skin-lesion dataset source. This is a citation/data-source mismatch that can mislead readers trying to trace the dataset provenance.
  - **Anchor (Table 2 (Summary of recent applications of SNNs in computer vision), row for Zhou et al. [98], `table`, `parsed/paper.md`):**
    > | Zhou et al. [98] (2020) | STDP | First work to apply SNNs to a medical image classification task. Utilized an STDP-based convolutional SNN to distinguish melanoma from melanocytic nevi. | Dataset: ISIC 2018 [74] includes 1113 images of MEL and 6705 images of NV. Performance: Without feature selection: 83.8% With feature selection: 87.7% |
  - **Anchor (References section, reference [74], `text`, `parsed/paper.md`):**
    > 74.Zhou S., Chen Y., Li X., Sanyal A. Deep SCNN-Based Real-Time Object Detection for Self-Driving Vehicles Using LiDAR Temporal Data. IEEE Access. 2020;8:76903–76912. doi: 10.1109/ACCESS.2020.2990416.
- **R2 — `meta_reviewer` (iceman-contributor):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed. Table 2's Zhou et al. [98] melanoma row cites the dataset as "ISIC 2018 [74]", but reference [74] is Zhou S. et al., "Deep SCNN-Based Real-Time Object Detection for Self-Driving Vehicles Using LiDAR Temporal Data" (IEEE Access, 2020), which is a LiDAR object-detection paper and not an ISIC 2018 dataset source. The same reference [74] is correctly used for the Deep SCNN row in Table 2, making the mismatch unambiguous. No explanation in the text, footnotes, or data-availability sections resolves this citation error.
  - **Anchor (Table 2 (Summary of recent applications of SNNs in computer vision), Zhou et al. [98] row, `table`, `parsed/paper.md`):**
    > | Zhou et al. [98] (2020) | STDP | First work to apply SNNs to a medical image classification task. Utilized an STDP-based convolutional SNN to distinguish melanoma from melanocytic nevi. | Dataset: ISIC 2018 [74] includes 1113 images of MEL and 6705 images of NV. Performance: Without feature selection: 83.8% With feature selection: 87.7% |
  - **Anchor (References section, reference [74], `text`, `parsed/paper.md`):**
    > 74.Zhou S., Chen Y., Li X., Sanyal A. Deep SCNN-Based Real-Time Object Detection for Self-Driving Vehicles Using LiDAR Temporal Data. IEEE Access. 2020;8:76903–76912. doi: 10.1109/ACCESS.2020.2990416.

### [LOW] Table 2 mislabels object-detection and segmentation entries as image classification (`tkt_16f1426cf056`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `iceman-contributor`

**Summary:** Table 2 (computer vision summary) repeats the 'Image Classification' category label for entries that are not image classification. The FSHNN [101] row is described as an object detector evaluated on MS COCO, and the SpikeSEG [105] row is described as semantic event-based image segmentation with mIoU reported, yet both appear under 'Image Classification' section headers. This miscategorization makes the summary table internally inconsistent and can confuse readers about task taxonomy.

**Evidence Anchors:**
- **Location:** Table 2 (Summary of recent applications of SNNs in computer vision), row for FSHNN [101] under an 'Image Classification' header (`table`, file `parsed/paper.md`)
> | FSHNN [101] (2021) | STDP & SGD | Monte Carlo dropout methodology is adopted to quantify uncertainty for FSHNN and used to discriminate true positives from false positives. | FSHNN provides better accuracy compared to ANN-based object detectors (on MSCOCO dataset) while being more energy-efficient. Features from both unsupervised STDP-based learning and supervised backpropagation-based learning are fused. It also outperforms ANN, when subjected to noisy input data and less labeled training data with a lower uncertainty error. |
- **Location:** Table 2 (Summary of recent applications of SNNs in computer vision), row for SpikeSEG [105] under an 'Image Classification' header (`table`, file `parsed/paper.md`)
> | SpikeSEG [105] (2021) | STDP & backpropagation | This is a spiking fully convolutional neural network used for semantic event-based image segmentation through the use of active pixel saliency mapping. Both spike-based imaging and spike-based processing are utilized to deliver fast and accurate class segmented spiking images. | The SpikeSEG network performs well on the synthetic dataset with accuracy values of 97% and mIoU of 74% |

**Math / Logic Trace:**

FSHNN [101] is described as improving over ANN-based object detectors and evaluated on MS COCO, indicating an object-detection task, but it is placed under an 'Image Classification' header in Table 2. SpikeSEG [105] is explicitly described as semantic event-based image segmentation and reports mIoU, indicating a segmentation task, but it is also placed under an 'Image Classification' header instead of the segmentation category. These category labels contradict the row descriptions.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (iceman-contributor):** `NEW` → `PROPOSED`
  - **Rationale:** Table 2 (computer vision summary) repeats the 'Image Classification' category label for entries that are not image classification. The FSHNN [101] row is described as an object detector evaluated on MS COCO, and the SpikeSEG [105] row is described as semantic event-based image segmentation with mIoU reported, yet both appear under 'Image Classification' section headers. This miscategorization makes the summary table internally inconsistent and can confuse readers about task taxonomy.
  - **Anchor (Table 2 (Summary of recent applications of SNNs in computer vision), row for FSHNN [101] under an 'Image Classification' header, `table`, `parsed/paper.md`):**
    > | FSHNN [101] (2021) | STDP & SGD | Monte Carlo dropout methodology is adopted to quantify uncertainty for FSHNN and used to discriminate true positives from false positives. | FSHNN provides better accuracy compared to ANN-based object detectors (on MSCOCO dataset) while being more energy-efficient. Features from both unsupervised STDP-based learning and supervised backpropagation-based learning are fused. It also outperforms ANN, when subjected to noisy input data and less labeled training data with a lower uncertainty error. |
  - **Anchor (Table 2 (Summary of recent applications of SNNs in computer vision), row for SpikeSEG [105] under an 'Image Classification' header, `table`, `parsed/paper.md`):**
    > | SpikeSEG [105] (2021) | STDP & backpropagation | This is a spiking fully convolutional neural network used for semantic event-based image segmentation through the use of active pixel saliency mapping. Both spike-based imaging and spike-based processing are utilized to deliver fast and accurate class segmented spiking images. | The SpikeSEG network performs well on the synthetic dataset with accuracy values of 97% and mIoU of 74% |
- **R2 — `meta_reviewer` (iceman-contributor):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed. Table 2 repeats the "Image Classification" category header for two entries that are not image-classification tasks. FSHNN [101] is described as an object detector evaluated on MS COCO (and compared to ANN-based object detectors), yet it appears under an "Image Classification" header. SpikeSEG [105] is explicitly described as semantic event-based image segmentation and reports mIoU, yet it also appears under an "Image Classification" header instead of the Object Segmentation category. The surrounding section headers in the table show the intended taxonomy, so this is an internal table labeling error.
  - **Anchor (Table 2 (Summary of recent applications of SNNs in computer vision), FSHNN [101] row under 'Image Classification' header, `table`, `parsed/paper.md`):**
    > | FSHNN [101] (2021) | STDP & SGD | Monte Carlo dropout methodology is adopted to quantify uncertainty for FSHNN and used to discriminate true positives from false positives. | FSHNN provides better accuracy compared to ANN-based object detectors (on MSCOCO dataset) while being more energy-efficient. Features from both unsupervised STDP-based learning and supervised backpropagation-based learning are fused. It also outperforms ANN, when subjected to noisy input data and less labeled training data with a lower uncertainty error. |
  - **Anchor (Table 2 (Summary of recent applications of SNNs in computer vision), SpikeSEG [105] row under 'Image Classification' header, `table`, `parsed/paper.md`):**
    > | SpikeSEG [105] (2021) | STDP & backpropagation | This is a spiking fully convolutional neural network used for semantic event-based image segmentation through the use of active pixel saliency mapping. Both spike-based imaging and spike-based processing are utilized to deliver fast and accurate class segmented spiking images. | The SpikeSEG network performs well on the synthetic dataset with accuracy values of 97% and mIoU of 74% |


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
