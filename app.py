from llm_service import analyze_meeting

print("📝 AI Meeting Notes Analyzer")

while True:

    file_path = input("\nEnter meeting file path (or 'exit'): ")

    if file_path.lower() == "exit":
        break

    try:
        with open(file_path, "r", encoding="utf-8") as f:
            text = f.read()

        result = analyze_meeting(text)

        print("\n📊 Meeting Insights:\n")
        print(result)

    except Exception as e:
        print("❌ Error:", e)