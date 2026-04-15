document.addEventListener('DOMContentLoaded', function() {
    const btnClose = document.getElementById('btn-close');
    const btnRecharge = document.getElementById('btn-recharge');

    // URL 파라미터에서 데이터 읽기
    const urlParams = new URLSearchParams(window.location.search);
    const tabCount = urlParams.get('tabCount') || '0';
    const availableCredits = urlParams.get('available') || '0';
    const shortage = urlParams.get('shortage') || '0';

    // UI 업데이트
    document.getElementById('tab-count').textContent = tabCount + ' URLs';
    document.getElementById('available-credits').textContent = availableCredits + ' URLs';
    document.getElementById('shortage').textContent = shortage + ' URLs';

    btnClose.addEventListener('click', function() {
        window.parent.postMessage({ type: 'close' }, '*');
    });

    btnRecharge.addEventListener('click', function() {
        window.parent.postMessage({ type: 'close' }, '*');
    });
});