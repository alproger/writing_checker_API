const questionInput = document.getElementById("question");
const essayInput = document.getElementById("essay");
const checkBtn = document.getElementById("checkBtn");
const resultBox = document.getElementById("result");
const wordCount = document.getElementById("wordCount");

essayInput.addEventListener("input", function () {
    const words = essayInput.value.trim().split(/\s+/).filter(Boolean);
    wordCount.textContent = `${words.length} words`;
});

checkBtn.addEventListener("click", async function () {
    const question = questionInput.value.trim();
    const essay = essayInput.value.trim();

    if (question.length < 10) {
        showError("Please enter a valid Task 2 question.");
        return;
    }

    if (essay.length < 50) {
        showError("Please write a longer essay before checking.");
        return;
    }

    checkBtn.disabled = true;
    checkBtn.textContent = "Checking...";
    resultBox.classList.remove("hidden");
    resultBox.innerHTML = "<p>Checking your essay...</p>";

    try {
        const response = await fetch("/api/check", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ question, essay })
        });

        if (!response.ok) {
            throw new Error("Request failed");
        }

        const data = await response.json();
        showResult(data);
    } catch (error) {
        showError("Something went wrong. Please check your server and API key.");
    }

    checkBtn.disabled = false;
    checkBtn.textContent = "Check Writing";
});

function showError(message) {
    resultBox.classList.remove("hidden");
    resultBox.innerHTML = `<p class="error">${message}</p>`;
}

function showResult(data) {
    resultBox.innerHTML = `
        <h2>Estimated Band Score: ${safe(data.overall_band)}</h2>

        <div class="band-grid">
            <div class="band-box"><strong>${safe(data.task_response)}</strong><span>Task Response</span></div>
            <div class="band-box"><strong>${safe(data.coherence_and_cohesion)}</strong><span>Coherence</span></div>
            <div class="band-box"><strong>${safe(data.lexical_resource)}</strong><span>Vocabulary</span></div>
            <div class="band-box"><strong>${safe(data.grammar_range_and_accuracy)}</strong><span>Grammar</span></div>
            <div class="band-box"><strong>${safe(data.overall_band)}</strong><span>Overall</span></div>
        </div>

        <h3>Summary</h3>
        <p>${safe(data.summary)}</p>

        <h3>Strengths</h3>
        ${makeList(data.strengths)}

        <h3>Main Problems</h3>
        ${makeList(data.problems)}

        <h3>Grammar Corrections</h3>
        ${makeGrammarList(data.grammar_corrections)}

        <h3>Vocabulary Suggestions</h3>
        ${makeVocabularyList(data.vocabulary_suggestions)}

        <h3>Improvement Plan</h3>
        ${makeList(data.improvement_plan)}

        <h3>Improved Introduction</h3>
        <p>${safe(data.improved_intro)}</p>
    `;
}

function makeList(items) {
    if (!items || items.length === 0) {
        return "<p>No items.</p>";
    }

    return `<ul>${items.map(item => `<li>${safe(item)}</li>`).join("")}</ul>`;
}

function makeGrammarList(items) {
    if (!items || items.length === 0) {
        return "<p>No grammar corrections.</p>";
    }

    return `<ul>${items.map(item => `
        <li><b>${safe(item.wrong)}</b> → <b>${safe(item.correct)}</b><br>${safe(item.reason)}</li>
    `).join("")}</ul>`;
}

function makeVocabularyList(items) {
    if (!items || items.length === 0) {
        return "<p>No vocabulary suggestions.</p>";
    }

    return `<ul>${items.map(item => `
        <li><b>${safe(item.simple)}</b> → <b>${safe(item.better)}</b></li>
    `).join("")}</ul>`;
}

function safe(value) {
    if (value === undefined || value === null) {
        return "";
    }

    return String(value)
        .replaceAll("&", "&amp;")
        .replaceAll("<", "&lt;")
        .replaceAll(">", "&gt;")
        .replaceAll('"', "&quot;")
        .replaceAll("'", "&#039;");
}
