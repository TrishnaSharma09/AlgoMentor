from flask import Flask, request, jsonify
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app)

OPENROUTER_API_KEY = "YOUR_OPENROUTER_API_KEY"


def ask_ai(prompt):
    try:
        response = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {OPENROUTER_API_KEY}",
                "Content-Type": "application/json",
                "HTTP-Referer": "http://localhost:5000",
                "X-Title": "AlgoMentor"
            },
            json={
                "model": "openrouter/auto",
                "messages": [
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            },
            timeout=20
        )

        data = response.json()

        if "choices" in data:
            return data["choices"][0]["message"]["content"]

        print("AI response issue:", data)

    except Exception as e:
        print("AI Error:", e)

    return None


@app.route("/hint", methods=["POST"])
def get_hint():
    data = request.json

    prompt = f"""
    You are an expert DSA mentor.

    Problem:
    {data.get('problem', '')}

    Description:
    {data.get('description', '')}

    Difficulty:
    {data.get('difficulty', '')}

    Tags:
    {", ".join(data.get('tags', []))}

    Student Code:
    {data.get('code', '')}

    Give ONE conceptual hint only.
    Do NOT provide full code.
    """

    result = ask_ai(prompt)

    if result:
        return jsonify({"response": result})

    return jsonify({
        "response": "Think about repeated work in your current solution and what data structure could reduce it."
    })


@app.route("/complexity", methods=["POST"])
def analyze_complexity():
    data = request.json
    code = data.get("code", "")

    if len(code.strip()) < 40:
        return jsonify({
            "response": "Write some meaningful code first so I can analyze complexity."
        })

    prompt = f"""
    Analyze this coding solution.

    Problem:
    {data.get('problem', '')}

    Code:
    {code}

    Return:
    1. Time Complexity
    2. Space Complexity
    3. Optimization Suggestion
    4. Likely Pattern
    """

    result = ask_ai(prompt)

    if result:
        return jsonify({"response": result})

    return jsonify({
        "response": "AI complexity analysis temporarily unavailable."
    })


@app.route("/better", methods=["POST"])
def better_approach():
    data = request.json
    code = data.get("code", "")

    if len(code.strip()) < 40:
        return jsonify({
            "response": "Write your current attempt first so I can suggest a better approach."
        })

    prompt = f"""
    Mentor a student solving this LeetCode problem.

    Problem:
    {data.get('problem', '')}

    Code:
    {code}

    Explain:
    1. Why this may be suboptimal
    2. Better strategy
    3. Concept to study

    Do NOT provide full code.
    """

    result = ask_ai(prompt)

    if result:
        return jsonify({"response": result})

    return jsonify({
        "response": "AI better-approach suggestions temporarily unavailable."
    })


@app.route("/pattern", methods=["POST"])
def detect_pattern():
    data = request.json
    code = data.get("code", "")

    if len(code.strip()) < 40:
        return jsonify({
            "response": "Write some code first so I can detect the solving pattern."
        })

    prompt = f"""
    Identify the algorithmic pattern.

    Problem:
    {data.get('problem', '')}

    Description:
    {data.get('description', '')}

    Code:
    {code}

    Return:
    1. Primary Pattern
    2. Alternative Patterns
    3. Concepts to Revise
    """

    result = ask_ai(prompt)

    if result:
        return jsonify({"response": result})

    return jsonify({
        "response": "AI pattern detection temporarily unavailable."
    })


@app.route("/explain", methods=["POST"])
def explain_code():
    data = request.json
    code = data.get("code", "")

    if len(code.strip()) < 40:
        return jsonify({
            "response": "No meaningful code detected in the LeetCode editor. Write your solution first."
        })

    prompt = f"""
    Explain this student's solution like a DSA mentor.

    Problem:
    {data.get('problem', '')}

    Code:
    {code}

    Explain:
    1. What the code is doing step by step
    2. Why this logic works
    3. Time complexity intuition
    4. Space complexity intuition

    Be specific to THIS code.
    """

    result = ask_ai(prompt)

    if result:
        return jsonify({"response": result})

    return jsonify({
        "response": "AI explanation temporarily unavailable. Try again in a few seconds."
    })


@app.route("/bugs", methods=["POST"])
def find_bugs():
    data = request.json
    code = data.get("code", "")

    if len(code.strip()) < 40:
        return jsonify({
            "response": "Write code first so I can review it for bugs."
        })

    prompt = f"""
    Review this code for possible bugs, logic flaws, inefficiencies, or edge case failures.

    Problem:
    {data.get('problem', '')}

    Code:
    {code}

    Return:
    - Possible bug(s)
    - Risky assumptions
    - Edge cases to test
    """

    result = ask_ai(prompt)

    if result:
        return jsonify({"response": result})

    return jsonify({
        "response": "AI bug review temporarily unavailable."
    })


if __name__ == "__main__":
    app.run(debug=False)