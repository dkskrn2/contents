// 설정 초기화 및 이벤트 처리
document.addEventListener('DOMContentLoaded', function() {
    console.log('Settings iframe loaded');

    // URL 파라미터에서 설정값 즉시 읽기
    const urlParams = new URLSearchParams(window.location.search);
    const key = urlParams.get('key');
    const delay = urlParams.get('delay');

    if (key && delay) {
        // URL에서 가져온 설정값 즉시 적용
        document.getElementById('key-select').value = key;
        document.getElementById('delay-select').value = delay;
        updateActiveKeyName(key);
    }

    // 활성화 키 이름 업데이트 함수
    function updateActiveKeyName(keyCode) {
        let keyName = "Shift";
        switch(parseInt(keyCode)) {
            case 16: keyName = "Shift"; break;
            case 17: keyName = "Ctrl"; break;
            case 18: keyName = "Alt"; break;
            case 81: keyName = "Q"; break;
            case 65: keyName = "A"; break;
            case 90: keyName = "Z"; break;
            case 88: keyName = "X"; break;
            default: keyName = "Shift";
        }
        document.getElementById('active-key-name').textContent = keyName;
    }

    // 키 선택 변경 시 활성화 키 이름 업데이트
    document.getElementById('key-select').addEventListener('change', function() {
        updateActiveKeyName(this.value);
    });

    // 취소 버튼 이벤트
    document.getElementById('cancel-button').addEventListener('click', function() {
        window.parent.postMessage({ type: 'cancel' }, '*');
    });

    // 저장 버튼 이벤트
    document.getElementById('save-button').addEventListener('click', function() {
        const settings = {
            key: parseInt(document.getElementById('key-select').value),
            delay: parseFloat(document.getElementById('delay-select').value)
        };
        window.parent.postMessage({ type: 'save', settings: settings }, '*');
    });
});