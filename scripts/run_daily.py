from inference.pipeline import run_pipeline

if __name__ == "__main__":
    result = run_pipeline()
    print("=== Gold Prediction ===")
    print(result)