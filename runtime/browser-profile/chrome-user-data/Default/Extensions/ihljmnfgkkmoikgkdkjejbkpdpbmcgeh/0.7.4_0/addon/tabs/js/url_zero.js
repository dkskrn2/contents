document.addEventListener('DOMContentLoaded', function() {
    const btnClose = document.getElementById('btn-close');
    const btnRecharge = document.getElementById('btn-recharge');

    btnClose.addEventListener('click', function() {
        window.parent.postMessage({ type: 'close' }, '*');
    });

    btnRecharge.addEventListener('click', function() {
        window.parent.postMessage({ type: 'close' }, '*');
    });
});