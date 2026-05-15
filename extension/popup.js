async function getLeetCodeData() {
    const [tab] = await chrome.tabs.query({
        active: true,
        currentWindow: true
    });

    const results = await chrome.scripting.executeScript({
        target: { tabId: tab.id },
        func: () => {
            const desc = document.querySelector('[data-track-load="description_content"]');
            const problemText = desc ? desc.innerText : "";

            const titleEl = document.querySelector('div.text-title-large a');
            const problemTitle = titleEl ? titleEl.innerText : "Unknown Problem";

            const difficultyEl = document.querySelector('[diff]');
            const difficulty = difficultyEl ? difficultyEl.innerText : "Unknown";

            const tagEls = document.querySelectorAll('a[href*="/tag/"]');
            const tags = Array.from(tagEls).map(tag => tag.innerText);

            const codeLines = document.querySelectorAll('.view-line');
            let code = "";

            codeLines.forEach(line => {
                code += line.innerText + "\n";
            });

            return {
                code,
                problem: problemTitle,
                description: problemText,
                difficulty,
                tags
            };
        }
    });

    return results[0].result;
}

function requiresCode(endpoint) {
    return [
        "complexity",
        "better",
        "explain",
        "bugs"
    ].includes(endpoint);
}

function hasMeaningfulCode(code) {
    if (!code) return false;

    const lines = code
        .split("\n")
        .map(line => line.trim())
        .filter(line => line.length > 0);

    let meaningfulLines = 0;

    for (const line of lines) {
        // ignore braces
        if (line === "{" || line === "}") continue;

        // ignore class declarations
        if (/^class\s+\w+/.test(line)) continue;

        // ignore method/function definitions
        if (
            /^public\s+/.test(line) ||
            /^private\s+/.test(line) ||
            /^protected\s+/.test(line) ||
            /^def\s+/.test(line) ||
            /^function\s+/.test(line)
        ) {
            continue;
        }

        // ignore empty return
        if (line === "return;" || line === "pass") continue;

        meaningfulLines++;
    }

    return meaningfulLines > 0;
}
async function callBackend(endpoint) {
    const output = document.getElementById("responseBox");
    output.innerText = "Thinking...";

    try {
        const data = await getLeetCodeData();
        
        

        if (requiresCode(endpoint) && !hasMeaningfulCode(data.code)) {
            output.innerText =
                "No meaningful code detected in the LeetCode editor. Write your solution first.";
            return;
        }

        const response = await fetch(`http://127.0.0.1:5000/${endpoint}`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                code: data.code,
                problem: data.problem,
                description: data.description,
                difficulty: data.difficulty,
                tags: data.tags
            })
        });

        const result = await response.json();
        output.innerText = result.response || "No response";

    } catch (err) {
        output.innerText = "Error: " + err.message;
    }
}

document.getElementById("hintBtn").addEventListener("click", () => callBackend("hint"));
document.getElementById("complexityBtn").addEventListener("click", () => callBackend("complexity"));
document.getElementById("approachBtn").addEventListener("click", () => callBackend("better"));
document.getElementById("patternBtn").addEventListener("click", () => callBackend("pattern"));
document.getElementById("explainBtn").addEventListener("click", () => callBackend("explain"));
document.getElementById("bugBtn").addEventListener("click", () => callBackend("bugs"));