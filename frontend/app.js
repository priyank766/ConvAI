const actionBtn = document.getElementById('actionButton');
const btnText = document.getElementById('btnText');
const orb = document.getElementById('orb');

let isCallActive = false;

function updateUI(active) {
    isCallActive = active;
    if (active) {
        orb.classList.add('active');
        btnText.textContent = "End Call";
        actionBtn.classList.add('active');
    } else {
        orb.classList.remove('active');
        btnText.textContent = "Call AI agent";
        actionBtn.classList.remove('active');
    }
}

actionBtn.addEventListener('click', async () => {
    if (!isCallActive) {
        // Start Call
        updateUI(true);
        try {
            const response = await fetch('/start', { method: 'POST' });
            const data = await response.json();
            console.log(data.message);
        } catch (error) {
            console.error('Error starting call:', error);
            updateUI(false);
        }
    } else {
        // End Call
        try {
            const response = await fetch('/stop', { method: 'POST' });
            const data = await response.json();
            console.log(data.message);
        } catch (error) {
            console.error('Error stopping call:', error);
        } finally {
            updateUI(false);
        }
    }
});
