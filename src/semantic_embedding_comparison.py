import sys
from sentence_transformers import SentenceTransformer, util
import json

def load_sentences(filename):
    """Load sentences from a text file, one per line."""
    with open(filename, 'r', encoding='utf-8') as f:
        return [line.strip() for line in f if line.strip()]

def compare_embeddings(baseline_file, translated_file, output_file):
    """Compare semantic similarity between baseline and back-translated sentences."""

    # Load sentences
    baseline_sentences = load_sentences(baseline_file)
    translated_sentences = load_sentences(translated_file)

    # Check if counts match
    if len(baseline_sentences) != len(translated_sentences):
        print(f"Warning: Baseline has {len(baseline_sentences)} sentences, "
              f"but back-translated has {len(translated_sentences)} sentences")

    # Load pre-trained model for embeddings
    print("Loading embedding model...")
    model = SentenceTransformer('all-MiniLM-L6-v2')

    # Generate embeddings
    print("Generating embeddings for baseline sentences...")
    baseline_embeddings = model.encode(baseline_sentences, convert_to_tensor=True)

    print("Generating embeddings for back-translated sentences...")
    translated_embeddings = model.encode(translated_sentences, convert_to_tensor=True)

    # Calculate semantic similarity
    print("Calculating semantic similarity...")
    results = []

    for i in range(min(len(baseline_sentences), len(translated_sentences))):
        baseline = baseline_sentences[i]
        translated = translated_sentences[i]

        # Cosine similarity (0 to 1, where 1 is identical)
        similarity = util.pytorch_cos_sim(
            baseline_embeddings[i],
            translated_embeddings[i]
        ).item()

        results.append({
            "index": i + 1,
            "baseline": baseline,
            "back_translated": translated,
            "semantic_similarity": round(similarity, 4)
        })

    # Write results to file
    print(f"Writing results to {output_file}...")
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    # Print summary statistics
    similarities = [r["semantic_similarity"] for r in results]
    avg_similarity = sum(similarities) / len(similarities) if similarities else 0

    print("\n" + "="*60)
    print("SEMANTIC COMPARISON RESULTS")
    print("="*60)
    print(f"Total pairs compared: {len(results)}")
    print(f"Average semantic similarity: {avg_similarity:.4f}")
    print(f"Min similarity: {min(similarities):.4f}")
    print(f"Max similarity: {max(similarities):.4f}")
    print(f"\nDetailed results saved to: {output_file}")
    print("="*60)

if __name__ == "__main__":
    # Check if user provided command-line arguments
    if len(sys.argv) > 1:
        # Mode 1: User-provided arguments
        if len(sys.argv) != 4:
            print("Usage: python semantic_embedding_comparison.py <baseline_file> <translated_file> <output_file>")
            print("\nOr run without arguments to process all 5 predefined corruption levels:")
            print("  python semantic_embedding_comparison.py")
            sys.exit(1)

        baseline_file = sys.argv[1]
        translated_file = sys.argv[2]
        output_file = sys.argv[3]

        try:
            compare_embeddings(baseline_file, translated_file, output_file)
        except FileNotFoundError as e:
            print(f"Error: {e}")
            sys.exit(1)
        except Exception as e:
            print(f"Error: {e}")
            sys.exit(1)
    else:
        # Mode 2: Default - Process all 5 predefined corruption levels
        baseline_file = "baseline_english_sentences.txt"
        corrupted_percentage_list = ["_10.txt", "_20.txt", "_30.txt", "_40.txt", "_50.txt"]
        translated_file = "translated_sentences"
        output_file = "comparison_results"

        print("No arguments provided. Processing all 5 predefined corruption levels...\n")

        try:
            for corrupted_percentage in corrupted_percentage_list:
                print(f"\nProcessing {corrupted_percentage[1:-4]}% corruption level...")
                compare_embeddings(
                    baseline_file,
                    translated_file + corrupted_percentage,
                    output_file + corrupted_percentage
                )
        except FileNotFoundError as e:
            print(f"Error: {e}")
            sys.exit(1)
        except Exception as e:
            print(f"Error: {e}")
            sys.exit(1)
