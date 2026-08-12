// Shows a loading spinner on submit so the user gets feedback
// while the prediction request is processing.
document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('sentiment-form');
    if (!form) return;

    form.addEventListener('submit', () => {
        document.getElementById('btn-text').classList.add('d-none');
        document.getElementById('btn-spinner').classList.remove('d-none');
    });
});