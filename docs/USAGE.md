# Usage Guide: semantic_embedding_comparison.py

The `semantic_embedding_comparison.py` script has **two operating modes**:

## Mode 1: Custom Arguments (Single Comparison)

Compare any two custom files - baseline and back-translated sentences.

### Syntax
```bash
python src/semantic_embedding_comparison.py <baseline_file> <translated_file> <output_file>
```

### Parameters
- `<baseline_file>`: Path to file containing original baseline sentences (one per line)
- `<translated_file>`: Path to file containing back-translated sentences (one per line)
- `<output_file>`: Path where results JSON will be saved

### Example
```bash
python src/semantic_embedding_comparison.py \
  data/baseline/baseline_english_sentences.txt \
  data/corrupted/translated_sentences_25.txt \
  results/custom_comparison.txt
```

**Output**: JSON file with detailed similarity scores for each sentence pair

---

## Mode 2: Default (Batch Processing - All 5 Corruption Levels)

Process all 5 predefined corruption levels automatically without arguments.

### Syntax
```bash
python src/semantic_embedding_comparison.py
```

### Predefined Configurations

The script automatically processes these 5 pairs:

| Run | Baseline File | Translated File | Output File | Corruption Level |
|-----|---------------|-----------------|-------------|------------------|
| 1   | baseline_english_sentences.txt | translated_sentences_10.txt | comparison_results_10.txt | 10% |
| 2   | baseline_english_sentences.txt | translated_sentences_20.txt | comparison_results_20.txt | 20% |
| 3   | baseline_english_sentences.txt | translated_sentences_30.txt | comparison_results_30.txt | 30% |
| 4   | baseline_english_sentences.txt | translated_sentences_40.txt | comparison_results_40.txt | 40% |
| 5   | baseline_english_sentences.txt | translated_sentences_50.txt | comparison_results_50.txt | 50% |

### Execution from Project Root
```bash
cd circular-translation-analysis
python src/semantic_embedding_comparison.py
```

**Output**: 5 JSON files (one for each corruption level) saved to `results/`

---

## Output Format

### Console Output
```
Loading embedding model...
Generating embeddings for baseline sentences...
Generating embeddings for back-translated sentences...
Calculating semantic similarity...
Writing results to comparison_results_10.txt...

============================================================
SEMANTIC COMPARISON RESULTS
============================================================
Total pairs compared: 15
Average semantic similarity: 0.9612
Min similarity: 0.8878
Max similarity: 0.9991

Detailed results saved to: comparison_results_10.txt
============================================================
```

### JSON Output File Format
```json
[
  {
    "index": 1,
    "baseline": "Original English sentence",
    "back_translated": "Back-translated English sentence",
    "semantic_similarity": 0.9612
  },
  {
    "index": 2,
    "baseline": "Another original sentence",
    "back_translated": "Another back-translated sentence",
    "semantic_similarity": 0.9757
  }
  ...
]
```

---

## Installation Requirements

Before running the script, install dependencies:

```bash
pip install -r requirements.txt
```

### Required Packages
- `sentence-transformers>=2.2.0`
- `torch>=2.0.0`
- `numpy>=1.21.0`

---

## Error Handling

### FileNotFoundError
If input files don't exist:
```
Error: [Errno 2] No such file or directory: 'baseline_english_sentences.txt'
```

**Solution**: Verify file paths are correct and files exist in the correct directory

### Argument Count Mismatch
If wrong number of arguments provided:
```
Usage: python semantic_embedding_comparison.py <baseline_file> <translated_file> <output_file>

Or run without arguments to process all 5 predefined corruption levels:
  python semantic_embedding_comparison.py
```

---

## Examples

### Example 1: Batch Process All 5 Levels
```bash
cd circular-translation-analysis
python src/semantic_embedding_comparison.py
```

Processes: 10%, 20%, 30%, 40%, 50% corruption levels
Output: 5 JSON files in `results/`

### Example 2: Custom Single Comparison
```bash
python src/semantic_embedding_comparison.py \
  data/baseline/baseline_english_sentences.txt \
  data/corrupted/translated_sentences_10.txt \
  results/test_10.txt
```

Processes: Only 10% corruption level
Output: 1 JSON file (`results/test_10.txt`)

### Example 3: Custom Files Outside Project
```bash
python src/semantic_embedding_comparison.py \
  /path/to/my/original.txt \
  /path/to/my/translated.txt \
  /path/to/my/output.json
```

Processes: Your custom files
Output: Results in specified location

---

## Tips & Tricks

### Quick Check on Single Corruption Level
Instead of running all 5, test with just one:
```bash
python src/semantic_embedding_comparison.py \
  data/baseline/baseline_english_sentences.txt \
  data/corrupted/translated_sentences_50.txt \
  results/test_50_percent.txt
```

### Working with Different Data
Use Mode 1 with any compatible text files:
```bash
python src/semantic_embedding_comparison.py \
  data/my_sentences.txt \
  data/my_translations.txt \
  results/my_results.txt
```

### Analyzing Results
View the JSON output:
```bash
# Pretty print JSON results
python -m json.tool results/comparison_results_10.txt | head -50
```

---

## Performance Notes

- **Model Loading**: First run downloads the embedding model (~50MB) - may take time
- **Subsequent Runs**: Model is cached - much faster after first run
- **Batch Processing**: Processing all 5 levels takes ~5-15 minutes depending on system
- **Single Comparison**: Single comparison takes ~1-3 minutes

---

For more details, see:
- `DESIGN.md` - Technical architecture
- `README.md` - Project overview and results
- Agent specs in `docs/agents/` - Translation agent details

