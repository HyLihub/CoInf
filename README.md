# Hold or Fold: Capability-Aware Efficient Collaborative Inference between Small and Large Language Models

Haoyang Li, Weijia Shi, Zhaoyuan Zhang, Zhen Huang, Yifan Yang, Zhihuang Liu, Huan Zhou, Baokang Zhao, and Dezun Dong

---

Companion page for the AAAI 2027 paper “[Hold or Fold: Capability-Aware Efficient Collaborative Inference between Small and Large Language Models](https://github.com/HyLihub/CoInf)”.

<p align="center">
<img src="figs/main.png" width="900">
</p>

# Abstract

Collaborative inference between small language models (SLMs) and large language models (LLMs) aims to reduce inference cost by using SLMs for tractable queries and LLMs for more demanding ones. Yet representative paradigms face an information–cost dilemma: pre-generation routing lacks behavioral evidence from SLM decoding, whereas post-generation cascading incurs the full SLM decoding cost before escalation. We find that combining complementary capability features derived from the SLM's predictive distributions provides early evidence of eventual response correctness. However, the most informative feature subset varies across queries. To address these challenges, we propose **CoInf** (Efficient **Co**llaborative **Inf**erence between SLMs and LLMs), an efficient, capability-aware framework that adapts both feature selection and escalation timing to each query. After a short warm-up, its Query-Adaptive Capability Sensor selects a query-specific feature subset, while its Prefix Early-Exit Escalator monitors the resulting capability-risk score, terminates SLM decoding, and routes the query to an LLM once the score crosses an escalation threshold. Across five benchmarks and six SLM–LLM pairs, CoInf improves accuracy by up to 19.2% at matched cost and reduces cost by up to 68.1% at matched accuracy relative to the strongest baseline. For escalated queries, it avoids 79.2% of SLM response tokens on average.

# CoInf

CoInf makes the collaboration decision while the SLM is still decoding. A short warm-up prefix supplies early evidence of whether the SLM is likely to finish correctly. The system then chooses what to watch, and when to stop.

The overview above has two stages.

- **Query-Adaptive Capability Sensor** (the synthesizer in the figure). The useful capability evidence is not the same for every query, in either membership or size. After the warm-up, the sensor keeps a subset that fits the query at hand, and that subset is what later steps rely on.
- **Prefix Early-Exit Escalator.** Decoding continues under the selected subset. The escalator maintains one capability-risk score for that subset. Crossing the escalation boundary stops the SLM and passes the query to the LLM. If the boundary is never crossed, the completed SLM response is the answer. The boundary is the point at which further SLM tokens are no longer worth their cost.

Hold means the SLM finishes the query. Fold means the query is handed to the LLM before that happens.

The Python files follow the same split. They name the stages and the intended order of calls. They do not contain feature definitions, training, thresholds, or model calls.

```text
demo.py               # the call a user would make
coinf/pipeline.py     # hold with the SLM, or fold to the LLM
coinf/sensor.py       # which capability features to watch
coinf/escalator.py    # when to stop the SLM and escalate
```

# Dataset

`data/token_logprobs.csv` is the column layout of an SLM decoding trace. The file in this repository contains the header only.

Each row is one candidate token at one decoding step. Rows with the same `task_id` and `step` belong to the same position. `generated_token` is the token the SLM actually emitted there, and it is repeated on every candidate row of that step. Candidates are ordered by `rank`; the row with `rank` 1 is the emitted token.

| Column | Meaning |
| --- | --- |
| `task_id` | Identifier of the query |
| `step` | Decoding step, starting from 0 |
| `generated_token` | Token emitted at this step |
| `candidate_token` | One candidate considered at this step |
| `probability` | Probability of that candidate |
| `logprob` | Log-probability of that candidate |
| `rank` | Rank of that candidate; 1 is the emitted token |


# Citation

If you find CoInf useful for your research, please cite:

```bibtex
@inproceedings{licoinf,
  title={Hold or Fold: Capability-Aware Efficient Collaborative Inference between Small and Large Language Models},
  author={Li, Haoyang and Shi, Weijia and Zhang, Zhaoyuan and Huang, Zhen and Yang, Yifan and Liu, Zhihuang and Zhou, Huan and Zhao, Baokang and Dong, Dezun},
  booktitle={Proceedings of the AAAI Conference on Artificial Intelligence},
  year={2027}
}
```

---

**We are building further on this work. Please contact the second author if you have any questions.**
