
let RunSentimentAnalysis = () => {
    const textToAnalyze =
        document.getElementById("textToAnalyze").value;

    const result =
        document.getElementById("system_response");

    let xhttp = new XMLHttpRequest();

    xhttp.onreadystatechange = function () {
        if (this.readyState === 4) {
            if (this.status === 200) {
                result.textContent = this.responseText;
            } else {
                result.textContent =
                    "Error connecting to the server.";
            }
        }
    };

    xhttp.open(
        "GET",
        "/emotionDetector?textToAnalyze=" +
        encodeURIComponent(textToAnalyze),
        true
    );

    xhttp.send();
};
