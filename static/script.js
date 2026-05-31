document.getElementById('fraud-form').addEventListener('submit', async function(e) {
    e.preventDefault();

    const btnText = document.querySelector('.btn-text');
    const loader = document.getElementById('btn-loader');
    const resultContainer = document.getElementById('result-container');
    const resultStatus = document.getElementById('result-status');
    const probabilityScore = document.getElementById('probability-score');
    const progressFill = document.getElementById('progress-fill');

    // Loading state
    btnText.style.display = 'none';
    loader.style.display = 'block';
    resultContainer.classList.add('hidden');

    const payload = {
        transaction_type: document.getElementById('transaction_type').value,
        amount: parseFloat(document.getElementById('amount').value),
        oldbalanceOrg: parseFloat(document.getElementById('oldbalanceOrg').value),
        newbalanceOrig: parseFloat(document.getElementById('newbalanceOrig').value),
        oldbalanceDest: parseFloat(document.getElementById('oldbalanceDest').value),
        newbalanceDest: parseFloat(document.getElementById('newbalanceDest').value)
    };

    try {
        const response = await fetch('/predict', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(payload)
        });

        const data = await response.json();

        if (data.error) {
            alert(data.error);
            return;
        }

        const probPercentage = (data.probability * 100).toFixed(2);

        // Update UI based on prediction
        resultContainer.classList.remove('hidden');
        probabilityScore.textContent = `${probPercentage}%`;

        // Small delay to allow the CSS animation to trigger properly
        setTimeout(() => {
            progressFill.style.width = `${probPercentage}%`;
        }, 50);

        if (data.is_fraud) {
            resultStatus.textContent = '🚨 FRAUDULENT TRANSACTION';
            resultStatus.className = 'result-status status-fraud';
            progressFill.style.background = 'linear-gradient(90deg, #ef4444, #b91c1c)';
        } else {
            resultStatus.textContent = '✅ SAFE TRANSACTION';
            resultStatus.className = 'result-status status-safe';
            progressFill.style.background = 'linear-gradient(90deg, #10b981, #059669)';
        }

    } catch (error) {
        console.error('Error:', error);
        alert('An error occurred while connecting to the server. Make sure the backend is running.');
    } finally {
        // Reset loading state
        btnText.style.display = 'block';
        loader.style.display = 'none';
    }
});
