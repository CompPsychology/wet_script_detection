# Language-Based Detection of Adherence to Evidence-Based Psychotherapy Scripts

Code for the publication *Language-Based Detection of Adherence to Evidence-Based Psychotherapy Scripts* (CLPsych 2026).

We frame written exposure therapy (WET) script-adherence detection as a binary classification task: given a therapist utterance and a reference script, did the therapist deliver the script? This work compares four text-similarity metrics against two LLM baselines on 351 annotated therapist utterance–script pairs.



## Overview
 
The pipeline has three parts:
 
1. **Text-similarity classification.** ROUGE-1 recall, ROUGE-2 recall, ROUGE-L recall, and BLEU score each (script, utterance) pair in `[0, 1]`. A decision threshold is optimized per fold using stratified group k-fold cross-validation grouped by script.
2. **LLM baselines.** GPT-4o-mini and GPT-5.2 classify each pair via few-shot prompting, with 20 independent runs aggregated by majority vote.
3. **Analysis.** Performance metrics, error profiles broken down by adherence category, and pairwise McNemar's exact tests across all methods.

## Repository contents
 
| File | Description |
|------|-------------|
| `script_detection.ipynb` | Full pipeline: data loading, text-similarity CV, LLM baselines, analysis |
| `prompt.py` | System prompt used for LLM baselines |

## Setup

Requires Python 3.9+.

For the LLM baselines, set Azure OpenAI credentials in a `.env` file:
 
```
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_API_KEY=your-key-here
```

## Citation
 
If you use this code, please cite the paper:
 
```bibtex
@inproceedings{campione2026language,
  title     = {Language-Based Detection of Adherence to Evidence-Based Psychotherapy Scripts},
  author    = {Campione, Samuel T. and Stade, Elizabeth C. and Losavio, Stefanie and Singhvi, Shreya and Xuan, William and Bui, Tony and Martin Lopez, Maria and Subrahmanya, Shashanka and Schuhmann, Bailee B. and Worley, Courtney and Wiltsey Stirman, Shannon and Eichstaedt, Johannes C. and Schwartz, H. Andrew},
  booktitle = {Proceedings of the 11th Workshop on Computational Linguistics and Clinical Psychology (CLPsych)},
  year      = {2026}
}
```
