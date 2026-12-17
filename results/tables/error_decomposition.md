# Paraphrase-test error decomposition (% of paraphrase pairs, mean ± std over seeds)

image_error = correct group, wrong, and also wrong under the template; wording_error = correct group, wrong only under the paraphrase.

| Configuration | Correct | Wrong-group | Image error | Wording error |
|---|---:|---:|---:|---:|
| baselines/mnet_bert_frozen_linear_concat | 83.63 ± 2.84 | 11.14 ± 3.09 | 4.66 ± 0.27 | 0.58 ± 0.13 |
| baselines/mnet_lstm_frozen_linear_concat | 79.34 ± 2.99 | 15.94 ± 3.42 | 4.49 ± 0.43 | 0.23 ± 0.04 |
| baselines/vit_bert_frozen_linear_concat | 83.95 ± 1.49 | 9.93 ± 1.74 | 5.61 ± 0.21 | 0.51 ± 0.06 |
| combined/mnet_bert_finetuned_mutan | 81.79 ± 1.03 | 14.15 ± 1.11 | 4.04 ± 0.09 | 0.02 ± 0.02 |
| combined/mnet_bert_finetuned_mutan_paraphrases | 95.79 ± 0.21 | 0.00 ± 0.00 | 4.20 ± 0.21 | 0.00 ± 0.01 |
| combined/mnet_lstm_finetuned_concat_raw | 80.35 ± 1.16 | 15.60 ± 1.22 | 3.88 ± 0.04 | 0.16 ± 0.07 |
| combined/mnet_lstm_finetuned_concat_raw_paraphrases | 95.68 ± 0.15 | 0.00 ± 0.00 | 4.30 ± 0.15 | 0.02 ± 0.01 |
| combined/vit_bert_finetuned_mutan | 81.12 ± 0.74 | 14.52 ± 0.82 | 4.33 ± 0.07 | 0.03 ± 0.02 |
| combined/vit_bert_finetuned_mutan_paraphrases | 95.33 ± 0.19 | 0.00 ± 0.00 | 4.65 ± 0.18 | 0.01 ± 0.01 |
| encoder_finetuning/mnet_bert_finetuned_linear_concat | 86.47 ± 1.44 | 9.38 ± 1.43 | 3.91 ± 0.20 | 0.25 ± 0.08 |
| encoder_finetuning/mnet_bert_finetuned_linear_concat_paraphrases | 95.02 ± 0.13 | 0.09 ± 0.06 | 4.73 ± 0.08 | 0.15 ± 0.05 |
| encoder_finetuning/mnet_lstm_finetuned_linear_concat | 83.49 ± 1.61 | 11.97 ± 1.66 | 4.38 ± 0.13 | 0.16 ± 0.08 |
| encoder_finetuning/mnet_lstm_finetuned_linear_concat_paraphrases | 95.31 ± 0.06 | 0.00 ± 0.00 | 4.65 ± 0.05 | 0.03 ± 0.01 |
| encoder_finetuning/vit_bert_finetuned_linear_concat | 88.69 ± 2.35 | 6.93 ± 2.55 | 4.04 ± 0.12 | 0.34 ± 0.12 |
| encoder_finetuning/vit_bert_finetuned_linear_concat_paraphrases | 94.73 ± 0.08 | 0.01 ± 0.01 | 5.15 ± 0.04 | 0.11 ± 0.03 |
| fusion/mnet_bert_frozen_concat_raw | 86.89 ± 0.47 | 6.81 ± 0.91 | 4.89 ± 0.09 | 1.41 ± 0.35 |
| fusion/mnet_bert_frozen_linear_multiply | 89.95 ± 0.29 | 4.06 ± 0.44 | 5.33 ± 0.24 | 0.66 ± 0.05 |
| fusion/mnet_bert_frozen_linear_plus | 86.47 ± 0.87 | 7.48 ± 1.20 | 4.74 ± 0.22 | 1.32 ± 0.17 |
| fusion/mnet_bert_frozen_mutan | 81.76 ± 1.20 | 13.19 ± 1.47 | 4.96 ± 0.27 | 0.08 ± 0.03 |
| fusion/mnet_lstm_frozen_concat_raw | 83.07 ± 1.23 | 12.00 ± 1.24 | 4.64 ± 0.21 | 0.29 ± 0.04 |
| fusion/mnet_lstm_frozen_linear_multiply | 76.79 ± 6.39 | 17.68 ± 7.47 | 4.16 ± 0.56 | 1.38 ± 1.26 |
| fusion/mnet_lstm_frozen_linear_plus | 78.99 ± 1.06 | 15.65 ± 0.98 | 5.15 ± 0.06 | 0.22 ± 0.11 |
| fusion/mnet_lstm_frozen_mutan | 48.16 ± 15.14 | 48.52 ± 15.61 | 2.42 ± 1.10 | 0.90 ± 0.66 |
| fusion/vit_bert_frozen_concat_raw | 85.71 ± 0.54 | 6.53 ± 0.49 | 6.40 ± 0.14 | 1.36 ± 0.13 |
| fusion/vit_bert_frozen_linear_multiply | 88.86 ± 0.54 | 3.46 ± 0.69 | 6.80 ± 0.19 | 0.89 ± 0.12 |
| fusion/vit_bert_frozen_linear_plus | 85.32 ± 0.43 | 7.44 ± 0.74 | 5.99 ± 0.06 | 1.25 ± 0.29 |
| fusion/vit_bert_frozen_mutan | 80.98 ± 0.62 | 13.37 ± 0.79 | 5.50 ± 0.21 | 0.16 ± 0.01 |
| self_attention/mnet_bert_frozen_self_attn | 82.59 ± 1.43 | 12.78 ± 1.51 | 4.23 ± 0.26 | 0.40 ± 0.10 |
| self_attention/mnet_lstm_frozen_self_attn | 74.32 ± 0.13 | 20.02 ± 0.01 | 5.47 ± 0.09 | 0.19 ± 0.05 |
| self_attention/vit_bert_frozen_self_attn | 86.00 ± 2.43 | 8.26 ± 2.78 | 5.14 ± 0.24 | 0.60 ± 0.15 |

# Cell analysis (disease × intent × test phrasing, pooled over seeds)

- combined/mnet_lstm_finetuned_concat_raw: 105 paraphrase cells in 21 groups; worst cell 0.0% (Blast on a rice leaf. | presence | Does this leaf exhibit lesions?); worst phrasing-vs-template gap -100.0 pts; groups with gap < -5: 8
- combined/mnet_lstm_finetuned_concat_raw_paraphrases: 105 paraphrase cells in 21 groups; worst cell 85.5% (Blast on a rice leaf. | perception | Looking at this leaf, what disease would you diagnose?); worst phrasing-vs-template gap -4.9 pts; groups with gap < -5: 0
- combined/mnet_bert_finetuned_mutan_paraphrases: 105 paraphrase cells in 21 groups; worst cell 85.0% (Brown spot on a rice leaf. | perception | Determine which disease affects the leaf shown.); worst phrasing-vs-template gap -4.3 pts; groups with gap < -5: 0
- combined/vit_bert_finetuned_mutan_paraphrases: 105 paraphrase cells in 21 groups; worst cell 83.9% (Brown spot on a rice leaf. | perception | Classify the disease on this leaf.); worst phrasing-vs-template gap -8.0 pts; groups with gap < -5: 2
