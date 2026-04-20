document.getElementById('predictBtn').addEventListener('click', async () => {
    const text = document.getElementById('userText').value;
    if (!text.trim()) {
        alert('Please enter some text.');
        return;
    }

    const resultDiv = document.getElementById('result');
    resultDiv.classList.remove('hidden');
    document.getElementById('moodLabel').innerText = '...';
    document.getElementById('confidence').innerText = 'Analyzing...';

    try {
        const response = await fetch('https://your-backend-url.onrender.com/predict', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ text: text })
        });
        const data = await response.json();
        if (response.ok) {
            document.getElementById('moodLabel').innerText = data.mood;
            document.getElementById('confidence').innerHTML = `Confidence: ${(data.confidence * 100).toFixed(1)}%`;
        } else {
            document.getElementById('moodLabel').innerText = 'Error';
            document.getElementById('confidence').innerText = data.detail || 'Something went wrong';
        }
    } catch (err) {
        document.getElementById('moodLabel').innerText = 'Network Error';
        document.getElementById('confidence').innerText = 'Check if backend is running.';
    }
});