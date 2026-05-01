from llm_service import call_ai

print("🤖 AI Research Assistant")

while True:

    topic = input("\nEnter topic (or 'exit'): ")
    if topic.lower() == "exit":
        break

    # Step 1: Explanation
    explanation = call_ai(f"Explain {topic} in simple terms.")

    # Step 2: Key Points
    key_points = call_ai(f"Give key points of this:\n{explanation}")

    # Step 3: Use Cases
    use_cases = call_ai(f"Give real-world use cases of {topic}")

    # Step 4: Summary
    summary = call_ai(f"Summarize this in 3 lines:\n{explanation}")

    print("\n📘 Explanation:\n", explanation)
    print("\n🔑 Key Points:\n", key_points)
    print("\n💡 Use Cases:\n", use_cases)
    print("\n📝 Summary:\n", summary)