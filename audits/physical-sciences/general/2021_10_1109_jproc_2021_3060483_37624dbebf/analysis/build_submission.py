import json, pathlib
root = pathlib.Path("/tmp/apr-swarm-work/paper_2ec7c5f8faae/data/papers/10_1109_jproc_2021_3060483_37624dbebf")
s1 = (root/"analysis/test_script1.py").read_text()
s2 = (root/"analysis/test_script2.py").read_text()

ticket1 = {
  "violation_type": "identification_flaw",
  "severity": "high",
  "title": "JPEG file size used as a stand-alone measure of human interpretability in Section IV-B",
  "summary": "Section IV-B ranks the three explanation methods by how easy people find them to understand using only the saved size of each heatmap picture: occlusion (698.4 bytes on VGG-16 and 693.6 bytes on ResNet-50) is called the most interpretable because its files are smallest, ahead of LRP (1828.3 and 2928.2 bytes) and Integrated Gradients (5795.0 and 5978.0 bytes). Saved size mainly reflects how smooth and repetitive a picture is, not how well a person understands it. The paper itself describes occlusion heatmaps as coarse region blobs and Integrated Gradients heatmaps as fine pixel-by-pixel detail, so the size ordering follows automatically from that smoothness difference and adds no evidence about human understanding. A completely blank heatmap, which explains nothing, would compress to the smallest file of all, while random noise, which also explains nothing, would be among the largest. No test with human readers is reported in this subsection to support the ranking.",
  "headline": "A smaller saved picture does not prove people understand it better",
  "impact_tier": "major",
  "claim_ids": ["C2"],
  "direction": "weakens",
  "anchors": [
    {
      "exact_quote": "interpretability can be\nquantified in terms of the amount of information contained in\nthe heatmap (e.g. as measured by the file size).",
      "location": "Section IV-B (Human Interpretability), paragraph defining the file-size measure",
      "source_kind": "text",
      "file_path": "parsed/paper.md"
    },
    {
      "exact_quote": "with a small associated file size is more likely to be inter-pretable by a human.",
      "location": "Section IV-B (Human Interpretability), same paragraph",
      "source_kind": "text",
      "file_path": "parsed/paper.md"
    },
    {
      "exact_quote": "We observe that occlusion produces the lowest file size and\nis therefore the most \u2018interpretable\u2019.",
      "location": "Section IV-B (Human Interpretability), paragraph interpreting the file-size table",
      "source_kind": "text",
      "file_path": "parsed/paper.md"
    },
    {
      "exact_quote": "Occlusion-based explanations\nare coarse and are indicating relevant regions rather than the\nrelevant pixel features.",
      "location": "Section IV opening paragraph (Fig. 5 setup), describing the three heatmap styles",
      "source_kind": "text",
      "file_path": "parsed/paper.md"
    },
    {
      "exact_quote": "1JPEG compression using the Pillow image processing library for python\nwith a quality setting of 75/100 (standard settings).",
      "location": "Section IV-B footnote 1 (JPEG saving settings for the file-size table)",
      "source_kind": "footnote",
      "file_path": "parsed/paper.md"
    }
  ],
  "math_or_logic_trace": "1) The reported ordering is numerically correct: Occlusion 698.4/693.6 bytes < LRP 1828.3/2928.2 < Integrated Gradients 5795.0/5978.0 on VGG-16/ResNet-50 (IG/Occ = 8.30x and 8.62x), so the flaw is the inference, not the arithmetic. 2) Counterexample at equal picture size (224x224): a blank heatmap carrying zero information compresses to 71 bytes while unstructured random noise compresses to 50202 bytes and a smooth informative blob to 5894 bytes (zlib used in the script as a transparent stand-in for the redundancy-exploiting JPEG saving described in the paper footnote). Both extremes are useless as explanations yet sit at opposite ends of the size scale, so size alone cannot monotonically identify understandability. 3) The paper's own Fig. 5 descriptions make the ordering mechanical: occlusion = coarse regions (smooth, highly compressible), Integrated Gradients = fine pixel-wise detail (irregular, poorly compressible). File size therefore re-measures spatial smoothness/granularity, not any measured human comprehension, and Section IV-B reports no reader study. The interpretability ranking in claim C2 is unsupported; the runtime ranking is unaffected.",
  "verification_script": s1,
  "verification_stdout": "VGG-16 IG/Occ = 8.3 LRP/Occ = 2.62\nResNet-50 IG/Occ = 8.62 LRP/Occ = 4.22\nblank_no_information 71\nsmooth_informative_blob 5894\nrandom_noise 50202\n",
  "related_flag_ids": []
}

ticket2 = {
  "violation_type": "identification_flaw",
  "severity": "high",
  "title": "Pixel-flipping comparison in Section IV-A mixes explanation granularity with inpainting geometry",
  "summary": "The faithfulness test in Figure 6 removes pixels one by one, in order of relevance, and fills each removed pixel back in with a simple inpainting method, then compares how fast the class score falls as the percentage of removed pixels grows. But the methods being compared produce different kinds of maps: occlusion marks coarse 32x32 regions (the paper says regions rather than pixel features), while Integrated Gradients and LRP mark individual pixels. At the same percentage removed, that means scattered single pixels for the pixel-wise methods versus solid contiguous holes for occlusion. Isolated pixels are easy to fill in from their neighbours, whereas the inside of a solid hole is far from any surviving pixel and fills in badly, leaving a visible artefact. So the curves also reflect how the filling method copes with each removal shape, not only how faithful each explanation is. This dressing also carries into the later reading that Integrated Gradients quickly builds an adversarial example: the fast early fall and later flattening of its curve cannot be separated from this scattered-versus-block filling difference using the reported test alone.",
  "headline": "Removing scattered dots and removing a solid block are not the same test, even at the same percentage",
  "impact_tier": "major",
  "claim_ids": ["C1"],
  "direction": "weakens",
  "anchors": [
    {
      "exact_quote": "occluding patches of size 32 \u00d7 32 pixels with\nstride 16.",
      "location": "Section IV opening paragraph (Fig. 5 setup), occlusion settings",
      "source_kind": "text",
      "file_path": "parsed/paper.md"
    },
    {
      "exact_quote": "Occlusion-based explanations\nare coarse and are indicating relevant regions rather than the\nrelevant pixel features.",
      "location": "Section IV opening paragraph (Fig. 5 setup), contrasting map styles",
      "source_kind": "text",
      "file_path": "parsed/paper.md"
    },
    {
      "exact_quote": "Integrated Gradients produces very fine\npixel-wise explanations containing both substantial amounts",
      "location": "Section IV opening paragraph (Fig. 5 setup), Integrated Gradients map style",
      "source_kind": "text",
      "file_path": "parsed/paper.md"
    },
    {
      "exact_quote": "are imputed using a simple inpainting algorithm, which avoids\nintroducing visual artefacts in the image.",
      "location": "Section IV-A, paragraph introducing the Figure 6 pixel-flipping experiment",
      "source_kind": "text",
      "file_path": "parsed/paper.md"
    },
    {
      "exact_quote": "after 10% flipping has lost most of its prediction score, but\nvisually appears almost intact.",
      "location": "Section IV-A, paragraph interpreting Integrated Gradients in Figure 6",
      "source_kind": "text",
      "file_path": "parsed/paper.md"
    }
  ],
  "math_or_logic_trace": "1) Treatment is not held constant across methods: occlusion relevance lives on 32x32 patches (1024 contiguous pixels per patch, stride 16), Integrated Gradients/LRP relevance lives on single pixels, and Algorithm 3 flips pixels individually (argsort of relevance) with simple inpainting replacement. Equal '% of pixels perturbed' therefore means different spatial treatments: many isolated holes versus few solid blocks. 2) Standalone demonstration with the same removed-pixel count (256) on the same synthetic texture: neighbour-filled isolated pixels reconstruct with MSE 3.243, while iterative neighbour-averaging inpainting of one contiguous 16x16 hole reconstructs with MSE 1466.883, a ratio of 452.37. Interior pixels of a block are far from observed data; isolated pixels are surrounded by it. Hence the inpainted images fed to the network differ systematically by method geometry, and score-decay speed confounds faithfulness with fill-in distortion. This directly undermines cross-method curve comparisons and the adversarial-example reading of the Integrated Gradients curve in claim C1 (a within-method comparison such as LRP on VGG-16 versus ResNet-50 is less affected).",
  "verification_script": s2,
  "verification_stdout": "scattered_pixels 256 block_pixels 256\ninpainting_MSE_scattered 3.243\ninpainting_MSE_block 1466.883\nblock_to_scattered_MSE_ratio 452.37\n",
  "related_flag_ids": []
}

submission = {
  "new_tickets": [ticket1, ticket2],
  "clean_audit_summary": None,
  "checks_performed": [
    "Recomputed Table 1 runtime ratios from the printed values (VGG-16: LRP/Occlusion 204.1/2.4 = 85.0x, LRP/Integrated Gradients 204.1/5.8 = 35.2x; ResNet-50: 188.7/4.0 = 47.2x and 188.7/8.7 = 21.7x), confirming the text statement that LRP is fastest by an order of magnitude on both networks.",
    "Recomputed the Section IV-B heatmap file-size ordering (Occlusion 698.4/693.6 bytes < LRP 1828.3/2928.2 < Integrated Gradients 5795.0/5978.0), confirming the printed ordering is arithmetically correct; the ticketed flaw is the interpretability inference drawn from it.",
    "Cross-checked the occlusion runtime against its settings: a 32x32 patch with stride 16 on a 224x224 image gives 13x13 = 169 forward evaluations per explanation, consistent with occlusion being slowest in Table 1 (2.4 and 4.0 explanations/sec), and Integrated Gradients at 25 evaluations (5 steps x 5 smoothed starts, Appendix A) sitting between occlusion and LRP; no contradiction found.",
    "Triaged forensics.json (0 flags across statcheck, grim, table_math, sample_drift, p_density, retractions, prompt_injection, seeded_rng, matrix_sem) and compared claims C1/C2 against Section IV text, Figure 6 caption, and Table 1; no additional arithmetic or table inconsistencies found in this scope.",
    "Ran a standalone compression counterexample for the file-size proxy: blank 224x224 heatmap compresses to 71 bytes, a smooth informative blob to 5894 bytes, and random noise to 50202 bytes, showing compressed size tracks redundancy rather than explanatory content.",
    "Ran a standalone inpainting-geometry demonstration: with equal removed-pixel counts (256), neighbour inpainting error is MSE 3.243 for scattered pixels versus 1466.883 for one contiguous block (ratio 452.37), showing the Figure 6 treatment differs by removal shape across methods."
  ]
}

out = root/"analysis/pkt_a47dfddb16a3_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False)+"\n")
print("written", out)
