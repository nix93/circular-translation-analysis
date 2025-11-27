# Circular Translation Analysis - Design Document

## Project Overview

This project investigates the robustness of circular translation pipelines when dealing with corrupted input text. The hypothesis is that translation errors compound through multiple language transitions, and the degree of input corruption correlates with translation quality degradation.

### Research Question
How does input text corruption (spelling errors, typos) affect the semantic preservation across a circular translation pipeline?

## System Architecture

### Translation Pipeline

```
English (Baseline)
    ↓
[Agent 1: English → French]
    ↓
French
    ↓
[Agent 2: French → Hebrew]
    ↓
Hebrew
    ↓
[Agent 3: Hebrew → English]
    ↓
English (Back-translated)
    ↓
[Comparison & Analysis]
    ↓
Semantic Similarity Score
```

### Components

#### 1. Translation Agents (3 agents)

Three specialized translation agents work in sequence to form the circular pipeline:

**Agent 1: English → French**
- **Specification**: `docs/agents/english-to-french-translator.md`
- **Purpose**: Translates potentially corrupted English input to French
- **Key Features**: Semantic accuracy, error tolerance for misspelled input, natural French fluency

**Agent 2: French → Hebrew**
- **Specification**: `docs/agents/french-hebrew-translator.md`
- **Purpose**: Bridges from Romance language (French) to Semitic language (Hebrew)
- **Key Features**: Cross-language family translation, tone preservation, idiomatic handling

**Agent 3: Hebrew → English**
- **Specification**: `docs/agents/hebrew-to-english-translator.md`
- **Purpose**: Back-translates from Hebrew to English for comparison with baseline
- **Key Features**: Natural English output, meaning preservation, contextual accuracy

Each agent is responsible for accurate translation while preserving semantic meaning across language transitions. Detailed operational specifications for each agent can be found in their respective markdown files in the `docs/agents/` directory.

#### 2. Input Data Sets (5 versions)
- **Version 1 (Baseline)**: Original, error-free sentences
- **Version 2**: 10% spelling/typo corruption
- **Version 3**: 20% spelling/typo corruption
- **Version 4**: 30% spelling/typo corruption
- **Version 5**: 40% spelling/typo corruption
- **Version 6**: 50% spelling/typo corruption

Each dataset contains 15 diverse English sentences.

#### 3. Analysis Tool
**Script**: `semantic_embedding_comparison.py`

Uses semantic embeddings (Sentence Transformers) to compare:
- Original baseline sentence
- Back-translated sentence from corrupted input

Outputs cosine similarity score (0-1, where 1 = identical meaning).

## Data Flow

### Input Data
```
data/
├── baseline/
│   └── baseline_english_sentences.txt (15 original sentences)
└── corrupted/
    ├── baseline_english_sentences_10.txt (10% corruption)
    ├── baseline_english_sentences_20.txt (20% corruption)
    ├── baseline_english_sentences_30.txt (30% corruption)
    ├── baseline_english_sentences_40.txt (40% corruption)
    └── baseline_english_sentences_50.txt (50% corruption)
```

### Processing
1. Each corrupted version is passed through the circular translation pipeline
2. Back-translated output is compared against baseline
3. Semantic similarity scores are calculated and stored

### Output Data
```
results/
├── semantic_results_10.json (similarity scores for 10% corruption)
├── semantic_results_20.json (similarity scores for 20% corruption)
├── semantic_results_30.json (similarity scores for 30% corruption)
├── semantic_results_40.json (similarity scores for 40% corruption)
├── semantic_results_50.json (similarity scores for 50% corruption)
└── summary_analysis.json (aggregated statistics & findings)
```

## Methodology

### Corruption Process
- **Method**: Random character insertion, deletion, and substitution
- **Distribution**: Uniformly distributed across sentences
- **Preservation**: Original sentence structure maintained; only spelling affected

### Evaluation Metric: Semantic Similarity
- **Model**: Sentence Transformers (`all-MiniLM-L6-v2`)
- **Algorithm**: Cosine similarity on sentence embeddings
- **Range**: 0 to 1 (1 = identical semantic meaning)
- **Interpretation**:
  - 0.90+ : Excellent semantic preservation
  - 0.80-0.90 : Good semantic preservation
  - 0.70-0.80 : Acceptable semantic preservation
  - <0.70 : Poor semantic preservation

## Expected Outcomes

### Hypothesis
As input corruption increases, back-translation semantic similarity decreases non-linearly.

### Key Metrics to Track
1. **Average similarity per corruption level**
2. **Similarity variance** (how consistent are results?)
3. **Minimum similarity** (worst-case performance)
4. **Degradation rate** (how much does quality drop per 10% corruption?)
5. **Failure threshold** (at what corruption % does system fail significantly?)

## Files and Responsibilities

### Source Code (`src/`)
- `semantic_embedding_comparison.py` - Main analysis script
- Configuration files for agents (if applicable)

### Data (`data/`)
- `baseline/` - Original sentences
- `corrupted/` - Corrupted versions (10%-50%)

### Results (`results/`)
- JSON files with detailed similarity scores
- Summary statistics and analysis

### Documentation (`docs/`)
- `DESIGN.md` - This file
- `README.md` - Project overview and instructions
- `ANALYSIS.md` - Detailed findings and interpretation

## Technical Stack

- **Language**: Python 3
- **NLP Model**: Sentence Transformers
- **Vector Processing**: PyTorch
- **Translation Agents**: [Specify your agents' technology]
- **Data Format**: JSON for results, TXT for sentences

## Future Enhancements

1. **Adaptive Retry Mechanism**: Retranslate if similarity < 0.85
2. **Language-Specific Analysis**: Separate metrics for each translation stage
3. **Context-Aware Translation**: Provide domain/context hints to agents
4. **Multi-pass Translation**: Draft → Review → Refine workflow
5. **Visualization**: Charts showing corruption vs. quality trade-off
6. **Statistical Analysis**: Correlation analysis and trend detection

## Success Criteria

✓ All 5 datasets processed through circular translation  
✓ Semantic similarity scores calculated for all pairs  
✓ Correlation between corruption level and translation quality established  
✓ Results aggregated in summary report  
✓ Findings documented with visualizations  

