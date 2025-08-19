import subprocess

print("🚀 Running ETL Pipeline...")

subprocess.run(["python", "extract.py"])
subprocess.run(["python", "transform.py"])
subprocess.run(["python", "load.py"])

print("✅ Pipeline completed successfully.")
