const API = "http://localhost:5000";

/* Make functions global for PyQt */
window.performSearch = performSearch;
window.voiceSearch = voiceSearch;
window.selectSuggestion = selectSuggestion;
window.tudungAutocomplete = tudungAutocomplete;

/* SEARCH */
async function performSearch() {
    const q = document.getElementById("searchInput").value;

    const res = await fetch(`${API}/search?q=${q}`);
    const data = await res.json();

    document.getElementById("results").innerHTML = "";

    data.forEach(item => {
        document.getElementById("results").innerHTML += `
            <div class="result-item">
                <a href="${item.url}" target="_self">${item.url}</a>
                <p>${item.content.substring(0, 200)}...</p>
            </div>
        `;
    });
}

/* AUTOCOMPLETE */
async function tudungAutocomplete() {
    const q = document.getElementById("searchInput").value;

    if (q.length < 1) {
        document.getElementById("suggestions").style.display = "none";
        return;
    }

    const res = await fetch(`${API}/suggest?q=${q}`);
    const suggestions = await res.json();

    let box = document.getElementById("suggestions");
    box.innerHTML = "";
    box.style.display = "block";

    suggestions.forEach(text => {
        box.innerHTML += `<div onclick="selectSuggestion('${text}')">${text}</div>`;
    });
}

function selectSuggestion(text) {
    document.getElementById("searchInput").value = text;
    document.getElementById("suggestions").style.display = "none";
}

/* TRENDING */
async function loadTrending() {
    const res = await fetch(`${API}/trending`);
    const data = await res.json();

    let list = document.getElementById("trendingList");
    list.innerHTML = "";

    data.forEach(term => {
        list.innerHTML += `<li>${term}</li>`;
    });
}
loadTrending();

/* VOICE SEARCH */
function voiceSearch() {
    const recognition = new webkitSpeechRecognition();
    recognition.lang = "en-US";

    recognition.onresult = function(event) {
        document.getElementById("searchInput").value =
            event.results[0][0].transcript;
    };

    recognition.start();
}

