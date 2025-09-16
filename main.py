"""Main script for the Bloom Filter experiment.

This script orchestrates the entire experiment:
1. Data loading
2. Bloom Filter construction
3. Performance simulation
4. Visualization generation
"""

from src.simulation import run_experiment
from src.visualization import create_performance_plots, print_results_summary


def main():
    """Main function of the script."""
    print("Starting Bloom Filter experiment")
    print("=" * 50)

    try:
        results = run_experiment()
        print_results_summary(results)

        print("\nGenerating charts...")
        create_performance_plots(results)

        print("\nExperiment completed successfully!")

    except FileNotFoundError as e:
        print(f"Error: File not found - {e}")
        print("Make sure the 'users.csv' file is present in the directory.")
    except Exception as e:
        print(f"Unexpected error: {e}")
        raise


if __name__ == "__main__":
    main()
